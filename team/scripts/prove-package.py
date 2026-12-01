#!/usr/bin/env python3
"""prove-package — runner-side HDAE prover (no local tool quota).
For each approved/pending/c8-* with meta.json: clone upstream main, apply the
test (PR.patch), run baseline (must pass), then per mutant: existing-only must
PASS (survives) and with-test must FAIL (killed). Writes state/proven.json.

Phase-2 hardening (owner directive 2026-11-28):
- strict anchor check: count(mu.old) before replace; 0 => anchor_ok=false,
  why=old-not-found, proven=false (kills the silent no-op trap); >1 =>
  first-match replace with anchor_count recorded, or context-scoped replace
  when mu.context is present (context must itself be unique).
- baseline failure: capture last 15 stderr lines into baseline_err and stop
  early — a broken test must never yield killed=true false positives.
- timeout=120 on every cargo test invocation; timeouts are reported as
  why=timeout, distinct from FAIL."""
import datetime, hashlib, json, os, re, subprocess, sys, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
U = Path("/tmp/prover-upstream")
CARGO_TIMEOUT = 120

def run(cwd, *a, timeout=None):
    return subprocess.run(list(a), cwd=cwd, capture_output=True, text=True,
        timeout=timeout,
        env={**os.environ, "CARGO_TARGET_X86_64_UNKNOWN_LINUX_GNU_RUSTFLAGS": "", "RUSTFLAGS": ""})

def reset():
    run(U,"git","checkout","-q","-B","workbase","origin/main")
    run(U,"git","reset","--hard","-q","origin/main")
    run(U,"git","clean","-fdq")

def cargo(crate, *filt):
    """One cargo test call with a hard timeout. Returns (ok, tail, timed_out)."""
    try:
        r = run(U, "cargo", "test", "-p", crate, "--lib", *filt, timeout=CARGO_TIMEOUT)
        tail = "\n".join(((r.stdout or "")+chr(10)+(r.stderr or "")).splitlines()[-25:])
        return r.returncode == 0, tail, False
    except subprocess.TimeoutExpired as e:
        err = e.stderr or b""
        if isinstance(err, bytes): err = err.decode(errors="replace")
        tail = "\n".join(err.splitlines()[-15:])
        return False, tail, True

def apply_mutant(src, mu):
    """Strict, counted replacement. Returns (new_src, info) or (None, info)."""
    old, new = mu["old"], mu["new"]
    cnt = src.count(old)
    if cnt == 0:
        return None, {"anchor_ok": False, "why": "old-not-found", "anchor_count": 0}
    ctx = mu.get("context")
    if ctx:
        ccnt = src.count(ctx)
        if ccnt != 1 or old not in ctx:
            return None, {"anchor_ok": False, "why": "context-not-unique", "anchor_count": cnt}
        mutated_ctx = ctx.replace(old, new, 1)
        return src.replace(ctx, mutated_ctx, 1), {"anchor_ok": True, "anchor_count": cnt, "scoped": True}
    # cnt>=1: replace first match only; record ambiguity when cnt>1
    info = {"anchor_ok": True, "anchor_count": cnt}
    return src.replace(old, new, 1), info

def main():
    if not (U/".git").exists():
        subprocess.run(["git","clone","--quiet","https://github.com/gmkurtzer/ginux.git",str(U)],check=True)
    run(U,"git","fetch","-q","origin","main"); reset()
    out={}
    for d in sorted((ROOT/"approved/pending").iterdir()):
        meta=d/"meta.json"
        if not meta.exists(): continue
        m=json.loads(meta.read_text()); crate=m["crate"]; filt=m["filter"]
        reset()
        r=run(U,"git","apply","--3way",str((d/"PR.patch").resolve()))
        if r.returncode!=0:
            out[d.name]={"proven":False,"why":"apply-fail",
                         "apply_err":"\n".join(((r.stdout or "")+chr(10)+(r.stderr or "")).splitlines()[-25:])}
            print(d.name,"APPLY-FAIL"); continue
        fmtchk=run(U,"cargo","fmt","-p",crate,"--","--check")
        if fmtchk.returncode!=0:
            out[d.name]={"proven":False,"why":"fmt-fail"}
            print(d.name,"FMT-FAIL"); continue
        cl=run(U,"cargo","clippy","-p",crate,"--tests","--","-D","warnings")
        if cl.returncode!=0:
            out[d.name]={"proven":False,"why":"clippy-fail"}
            print(d.name,"CLIPPY-FAIL"); continue
        base_ok, base_tail, base_to = cargo(crate, filt)
        if not base_ok:
            out[d.name]={"proven":False,"baseline":False,
                         "why":"timeout" if base_to else "baseline-fail",
                         "baseline_err":base_tail}
            print(d.name,"BASELINE-FAIL"); continue
        muts=[]; hard_fail=None
        for mu in m["mutants"]:
            # existing-only suite (no our test): mutant must SURVIVE
            reset()
            f=U/m["file"]; s=f.read_text()
            ms, info = apply_mutant(s, mu)
            if ms is None:
                muts.append({"name":mu["name"], **info, "survives":False, "killed":False})
                hard_fail = info["why"]; break
            f.write_text(ms)
            full_ok, full_tail, full_to = cargo(crate)
            survives = full_ok
            # with-test: mutant must be KILLED by our test
            reset()
            run(U,"git","apply","--3way",str((d/"PR.patch").resolve()))
            f=U/m["file"]; s=f.read_text()
            ms, info2 = apply_mutant(s, mu)
            if ms is None:
                muts.append({"name":mu["name"], **info, "survives":survives, "killed":False})
                hard_fail = info["why"]; break
            f.write_text(ms)
            wt_ok, wt_tail, wt_to = cargo(crate, filt)
            killed = (not wt_ok) and (not wt_to)
            entry={"name":mu["name"], **info, "survives":survives, "killed":killed}
            if full_to: entry["survives_timeout"]=True
            if wt_to: entry["killed_timeout"]=True; entry["why"]="timeout"
            muts.append(entry)
        good = (hard_fail is None) and base_ok and len(muts)>=2 and all(
            x.get("anchor_ok") and x["survives"] and x["killed"] for x in muts)
        bsha=run(U,"git","rev-parse","origin/main").stdout.strip()
        rec={"proven":good,"baseline":True,"base_sha":bsha,"mutants":muts,
             "patch_sha256": hashlib.sha256((d/"PR.patch").read_bytes()).hexdigest()}
        if hard_fail:
            rec["why"]=hard_fail
        elif not good:
            # explicit rejection reason — never leave why unset (phase-27 fix)
            if len(muts)<2:
                rec["why"]="too-few-mutants"
            else:
                nk=[x["name"] for x in muts if x.get("anchor_ok") and not x["killed"]]
                ns=[x["name"] for x in muts if x.get("anchor_ok") and not x["survives"]]
                bad=[x["name"] for x in muts if not x.get("anchor_ok")]
                parts=[]
                if bad: parts.append("anchor-fail:"+",".join(bad))
                if ns: parts.append("not-surviving:"+",".join(ns))
                if nk: parts.append("not-killed:"+",".join(nk))
                rec["why"]="; ".join(parts) or "unknown-rejection"
        out[d.name]=rec
        print(d.name,"PROVEN" if good else "NOT-PROVEN")
    # CUMULATIVE_PROVEN_STATE (phase 36): preserve prior proven:true entries
    # whose packages were archived after push; only this-run results override.
    pf=ROOT/"state/proven.json"
    if pf.exists():
        prev=json.loads(pf.read_text())
        for k,v in prev.items():
            if k not in out and v.get("proven"):
                out[k]=v
    pf.write_text(json.dumps(out,indent=1))
    print("proven:",sum(1 for v in out.values() if v["proven"]))
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    for k, v in out.items():
        if isinstance(v, dict) and v.get("proven"):
            with (ROOT/"state/pipeline-log.jsonl").open("a") as f:
                f.write(json.dumps({"ts": now, "event": "proof-approved", "pkg": k}) + "\n")
            try:
                import importlib.util as _ilu
                _spec = _ilu.spec_from_file_location("task_lease", str(ROOT / "team/scripts/task-lease.py"))
                _mod = _ilu.module_from_spec(_spec)
                _spec.loader.exec_module(_mod)
                _mod.release(k, "delivered")
            except Exception as _e:
                print("lease-release err", _e)
    dispatch_autopilot(out)

def _log_pipeline(rec):
    rec.setdefault("ts", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    with (ROOT / "state/pipeline-log.jsonl").open("a") as f:
        f.write(json.dumps(rec) + "\n")

def dispatch_autopilot(out):
    """Phase-13/14: fire pipeline-autopilot the moment new packages prove.
    Carries a correlation id so the proof run and the deploy run are linkable;
    dispatch failures are LOGGED to state/pipeline-log.jsonl (never silently
    swallowed) and the cron schedule stays as recovery. Strictly non-fatal for
    the proof itself; push approval remains in the trusted deploy workflow."""
    correlation = "proof-%s-%s" % (
        os.environ.get("GITHUB_RUN_ID", "local"),
        datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ"))
    try:
        new = [k for k, v in out.items() if isinstance(v, dict) and v.get("proven")]
        if not new:
            _log_pipeline({"event": "autopilot-dispatch", "ok": False, "why": "nothing-proven", "correlation": correlation})
            print("autopilot-dispatch: nothing proven, skip")
            return
        token = os.environ.get("PIPELINE_PAT") or os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        if not token:
            _log_pipeline({"event": "autopilot-dispatch", "ok": False, "why": "no-token", "correlation": correlation})
            print("autopilot-dispatch: no PIPELINE_PAT/GITHUB_TOKEN, skip")
            return
        repo = os.environ.get("GITHUB_REPOSITORY")
        if not repo:
            rem = subprocess.run(["git", "remote", "get-url", "origin"], cwd=ROOT,
                                 capture_output=True, text=True).stdout.strip()
            m = re.search(r"github\.com[:/](.+?)(?:\.git)?/?$", rem)
            repo = m.group(1) if m else None
        if not repo:
            _log_pipeline({"event": "autopilot-dispatch", "ok": False, "why": "no-repo", "correlation": correlation})
            print("autopilot-dispatch: cannot resolve repository, skip")
            return
        url = "https://api.github.com/repos/%s/actions/workflows/pipeline-autopilot.yml/dispatches" % repo
        body = {"ref": "main", "inputs": {"correlation": correlation,
                                          "proof_run_id": os.environ.get("GITHUB_RUN_ID", "")}}
        req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST", headers={
            "Authorization": "Bearer %s" % token,
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "prove-package",
        })
        with urllib.request.urlopen(req, timeout=20) as resp:
            _log_pipeline({"event": "autopilot-dispatch", "ok": True, "correlation": correlation,
                           "proven": sorted(new), "http": resp.status})
            print("autopilot-dispatch: HTTP %s correlation=%s proven=%d -> %s/pipeline-autopilot.yml"
                  % (resp.status, correlation, len(new), repo))
    except Exception as error:
        _log_pipeline({"event": "autopilot-dispatch", "ok": False, "why": str(error)[:200], "correlation": correlation})
        print("autopilot-dispatch: non-fatal failure (logged): %s" % error)

if __name__=="__main__": main()
