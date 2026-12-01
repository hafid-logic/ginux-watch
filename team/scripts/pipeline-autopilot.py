#!/usr/bin/env python3
"""pipeline-autopilot — keeps the PUSHED reserve at pushed_target (3) by pushing
built packages from approved/pending/ stock to the fork. NEVER opens upstream PRs:
opening on the owner's upstream repo is ALWAYS human (owner directive 2026-11-25).
It monitors hafid-logic open PRs only to report which reserves are ready to open.
Heavy mutation scanning lives on runners (mutation-scan.yml); this is light.
Token: PIPELINE_PAT (contents:write on fork). Modes: --dry-run, --selftest.
"""
import datetime, hashlib, json, os, subprocess, sys
import dedup
from pathlib import Path
import urllib.request

def cfg():
    c={}
    for line in Path("config/pipeline-autopilot.yml").read_text().splitlines():
        line=line.split("#")[0].strip()
        if ":" in line:
            k,v=line.split(":",1); c[k.strip()]=v.strip()
    return c

def api(tok, path):
    req=urllib.request.Request("https://api.github.com"+path,
        headers={"Authorization":"Bearer "+tok,"Accept":"application/vnd.github+json","User-Agent":"pipeline-autopilot"})
    return json.load(urllib.request.urlopen(req, timeout=30))

def open_refs(tok, up, author):
    return {p["head"]["ref"] for p in api(tok,f"/repos/{up}/pulls?state=open&per_page=100")
            if p["user"]["login"]==author}

def fork_branches(tok, fork, prefix):
    return [b["name"] for b in api(tok,f"/repos/{fork}/branches?per_page=100") if b["name"].startswith(prefix)]


def patch_hash_ok(expected, patch_bytes):
    """Phase-14: a proof authorizes only the exact patch that was proven.
    Legacy entries without a hash pass through; any mismatch must not deploy."""
    if not expected:
        return True, "no-hash-legacy"
    if hashlib.sha256(patch_bytes).hexdigest() == expected:
        return True, "patch-match"
    return False, "stale-proof"


def is_reserve(tok, up, fork, b):
    try:
        c=api(tok,f"/repos/{up}/compare/main...{fork.split('/')[0]}:{b}")
        return c.get("ahead_by",0)>0
    except Exception:
        return False

def log_decision(pkg, code):
    import json as _j
    lp=Path("state/pipeline-log.json")
    try: doc=_j.loads(lp.read_text()) if lp.exists() else {}
    except Exception: doc={}
    doc.setdefault("decisions",{})[pkg]=code
    lp.write_text(_j.dumps(doc,indent=1))
def stock_packages(stock_dir, prefix, pushed):
    proven={}
    pj=Path("state/proven.json")
    if pj.exists():
        try: proven=json.loads(pj.read_text())
        except Exception: proven={}
    out=[]
    for d in sorted(Path(stock_dir).iterdir()):
        if not (d/"PR.patch").exists(): continue
        entry = proven.get(d.name, {}) if proven else {}
        if not entry.get("proven"):
            log_decision(d.name,"skipped:not-proven"); continue
        ok, why = patch_hash_ok(entry.get("patch_sha256"), (d/"PR.patch").read_bytes())
        if not ok:
            print("STALE_PROOF_SKIP", d.name, why); log_decision(d.name,"skipped:stale-proof"); continue
        branch=prefix+d.name.replace("c8-","")
        if branch in pushed:
            log_decision(d.name,"skipped:already-pushed")
        else:
            out.append((d,branch))
    return out

def push_pkg(up, fork, tok, d, branch):
    work=Path("/tmp/autopilot-upstream")
    if not (work/".git").exists():
        subprocess.run(["git","clone","--quiet","https://github.com/"+up+".git",str(work)],check=True)
    def g(*a): return subprocess.run(["git","-C",str(work)]+list(a),capture_output=True,text=True)
    g("fetch","-q","origin","main")
    if dedup.already_on_main(work,d):
        print("DEDUP_SKIP",branch); return False
    g("checkout","-q","-B",branch,"FETCH_HEAD")
    r=g("am","--3way",str((d/"PR.patch").resolve()))
    if r.returncode!=0:
        g("am","--abort"); return False
    if g("diff","--quiet","FETCH_HEAD","HEAD").returncode==0:
        return False  # empty/stale
    fork_url = "https://x-access-token:" + tok + "@github.com/" + fork + ".git"
    ls = subprocess.run(["git", "-C", str(work), "ls-remote", fork_url, "refs/heads/" + branch],
                        capture_output=True, text=True)
    expected = ls.stdout.split()[0] if ls.stdout.strip() else None
    if expected:  # existing branch: lease against its current head (phase-12)
        subprocess.run(["git", "-C", str(work), "push", "--force-with-lease=refs/heads/" + branch + ":" + expected,
                        fork_url, branch], check=True)
    else:  # brand-new branch: plain push (nothing to clobber)
        subprocess.run(["git", "-C", str(work), "push", fork_url, branch], check=True)
    return True

def plan(open_count, reserves, stock, open_cap, pushed_tgt):
    # human opens; autopilot only refills the pushed reserve
    need=max(0, pushed_tgt-len(reserves))
    return {"open":open_count,"reserves":len(reserves),"stock":len(stock),
            "to_push":[b for _,b in stock[:need]],
            "ready_for_owner_to_open":reserves[:max(0,open_cap-open_count)]}

def selftest():
    assert plan(2,["a","b"],[("d1","c"),("d2","d")],3,3)["to_push"]==["c"]
    assert plan(3,["a","b","c"],[("d","x")],3,3)["to_push"]==[]
    assert plan(2,["a","b"],[],3,3)["to_push"]==[]
    assert plan(1,["a"],[],3,3)["ready_for_owner_to_open"]==["a"]
    import hashlib as _h
    assert patch_hash_ok(None, b"x")[0] is True
    assert patch_hash_ok(_h.sha256(b"x").hexdigest(), b"x") == (True, "patch-match")
    assert patch_hash_ok("deadbeef", b"x") == (False, "stale-proof")
    print("pipeline-autopilot selftest: PASS (7 cases)")
    return 0

UP=""
def trigger_harvest(repo):
    """Phase-14: harvest staleness rescans ONLY the affected crate — the crate
    of the top unproven candidate — instead of a fixed three-crate blast."""
    gt=os.environ.get("GITHUB_TOKEN")
    if not gt: print("no GITHUB_TOKEN for harvest"); return
    import time
    lj=Path("state/last-harvest.json"); now=time.time()
    if lj.exists():
        try:
            if now-json.loads(lj.read_text()).get("ts",0) < 1800: print("harvest cooldown"); return
        except Exception: pass
    crates=[]
    try:
        cands=json.loads(Path("state/author-candidates.json").read_text())
        cands=cands.get("candidates", cands)
        cands=[c for c in cands if c.get("ready_count",0)>=2]
        cands.sort(key=lambda c: c.get("score",0), reverse=True)
        if cands: crates=[cands[0].get("crate")]
    except Exception: pass
    if not crates: crates=["ginux-core"]
    fired=[]
    for crate in crates:
        body=json.dumps({"ref":"main","inputs":{"crate":crate}}).encode()
        req=urllib.request.Request("https://api.github.com/repos/"+repo+"/actions/workflows/mutation-scan.yml/dispatches",data=body,method="POST",headers={"Authorization":"Bearer "+gt,"Accept":"application/vnd.github+json","User-Agent":"autopilot","Content-Type":"application/json"})
        try: urllib.request.urlopen(req,timeout=30); fired.append(crate)
        except Exception as e: print("harvest",crate,"err",e)
    lj.write_text(json.dumps({"ts":now,"fired":fired}))
    print("harvest dispatched (affected-crate-only):",fired)


def maybe_dispatch_prover(repo):
    """Phase-12: when author-registry.json changed since the last autopilot run,
    dispatch package-prover.yml so new stock gets proven without manual waits."""
    import hashlib
    gt = os.environ.get("GITHUB_TOKEN")
    if not gt:
        return
    reg = Path("team/scripts/author-registry.json")
    if not reg.exists():
        return
    h = hashlib.sha256(reg.read_bytes()).hexdigest()
    lj = Path("state/last-registry-sha.txt")
    old = lj.read_text().strip() if lj.exists() else ""
    if h == old:
        return
    body = json.dumps({"ref": "main"}).encode()
    req = urllib.request.Request(
        "https://api.github.com/repos/" + repo + "/actions/workflows/package-prover.yml/dispatches",
        data=body, method="POST",
        headers={"Authorization": "Bearer " + gt, "Accept": "application/vnd.github+json",
                 "User-Agent": "pipeline-autopilot", "Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=30)
        lj.parent.mkdir(exist_ok=True)
        lj.write_text(h)
        print("package-prover dispatched (registry changed)")
    except Exception as e:
        print("prover dispatch err", e)



def maybe_dispatch_prover(repo):
    """Phase-12: when author-registry.json changed since the last autopilot run,
    dispatch package-prover.yml so new stock gets proven without manual waits."""
    import hashlib
    gt = os.environ.get("GITHUB_TOKEN")
    if not gt:
        return
    reg = Path("team/scripts/author-registry.json")
    if not reg.exists():
        return
    h = hashlib.sha256(reg.read_bytes()).hexdigest()
    lj = Path("state/last-registry-sha.txt")
    old = lj.read_text().strip() if lj.exists() else ""
    if h == old:
        return
    body = json.dumps({"ref": "main"}).encode()
    req = urllib.request.Request(
        "https://api.github.com/repos/" + repo + "/actions/workflows/package-prover.yml/dispatches",
        data=body, method="POST",
        headers={"Authorization": "Bearer " + gt, "Accept": "application/vnd.github+json",
                 "User-Agent": "pipeline-autopilot", "Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=30)
        lj.parent.mkdir(exist_ok=True)
        lj.write_text(h)
        print("package-prover dispatched (registry changed)")
    except Exception as e:
        print("prover dispatch err", e)



def maybe_dispatch_prover(repo):
    """Phase-12: when author-registry.json changed since the last autopilot run,
    dispatch package-prover.yml so new stock gets proven without manual waits."""
    import hashlib
    gt = os.environ.get("GITHUB_TOKEN")
    if not gt:
        return
    reg = Path("team/scripts/author-registry.json")
    if not reg.exists():
        return
    h = hashlib.sha256(reg.read_bytes()).hexdigest()
    lj = Path("state/last-registry-sha.txt")
    old = lj.read_text().strip() if lj.exists() else ""
    if h == old:
        return
    body = json.dumps({"ref": "main"}).encode()
    req = urllib.request.Request(
        "https://api.github.com/repos/" + repo + "/actions/workflows/package-prover.yml/dispatches",
        data=body, method="POST",
        headers={"Authorization": "Bearer " + gt, "Accept": "application/vnd.github+json",
                 "User-Agent": "pipeline-autopilot", "Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=30)
        lj.parent.mkdir(exist_ok=True)
        lj.write_text(h)
        print("package-prover dispatched (registry changed)")
    except Exception as e:
        print("prover dispatch err", e)



def maybe_dispatch_prover(repo):
    """Phase-12: when author-registry.json changed since the last autopilot run,
    dispatch package-prover.yml so new stock gets proven without manual waits."""
    import hashlib
    gt = os.environ.get("GITHUB_TOKEN")
    if not gt:
        return
    reg = Path("team/scripts/author-registry.json")
    if not reg.exists():
        return
    h = hashlib.sha256(reg.read_bytes()).hexdigest()
    lj = Path("state/last-registry-sha.txt")
    old = lj.read_text().strip() if lj.exists() else ""
    if h == old:
        return
    body = json.dumps({"ref": "main"}).encode()
    req = urllib.request.Request(
        "https://api.github.com/repos/" + repo + "/actions/workflows/package-prover.yml/dispatches",
        data=body, method="POST",
        headers={"Authorization": "Bearer " + gt, "Accept": "application/vnd.github+json",
                 "User-Agent": "pipeline-autopilot", "Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=30)
        lj.parent.mkdir(exist_ok=True)
        lj.write_text(h)
        print("package-prover dispatched (registry changed)")
    except Exception as e:
        print("prover dispatch err", e)

def proven_entry(d):
    import json as _j
    try: return _j.loads(Path("state/proven.json").read_text()).get(d.name,{})
    except Exception: return {}
def target_changed(d, base_sha):
    import json as _j, subprocess as _sp
    try: mf=_j.loads((d/"meta.json").read_text()).get("file")
    except Exception: mf=None
    if not mf: return False
    w=Path("/tmp/autopilot-upstream")
    if not (w/".git").exists(): return False
    _sp.run(["git","-C",str(w),"fetch","-q","origin","main"],capture_output=True)
    r=_sp.run(["git","-C",str(w),"diff","--quiet",base_sha,"origin/main","--",mf],capture_output=True)
    return r.returncode!=0
def additive_diff_gate(work, target_file):
    import subprocess as _sp
    d=_sp.run(["git","-C",str(work),"diff","origin/main...HEAD","--",target_file],capture_output=True,text=True).stdout
    deleted=[l for l in d.splitlines() if l.startswith("-") and not l.startswith("---")]
    if deleted: return "DIFF_NOT_PURE_ADDITIVE"
    added="\n".join(l for l in d.splitlines() if l.startswith("+") and not l.startswith("+++"))
    if "#[test]" not in added or "fn " not in added: return "NO_NEW_TEST_FN"
    return None

def specref_needs_repush(work, branch):
    # SPECREF_REPUSH: already-pushed is NOT a skip when the fork head message
    # violates the binding exactly-once Spec-Ref gate (phase 34).
    import subprocess as _sp
    r=_sp.run(['git','-C',str(work),'log','-1','--format=%B','forkhead'],capture_output=True,text=True)
    msg=r.stdout
    return msg.count('Spec-Ref:')!=1 or msg.count('Prepared with AI assistance; reviewed by me.')!=1

def main():
    global UP
    if "--selftest" in sys.argv: return selftest()
    correlation = os.environ.get("CORRELATION") or os.environ.get("GITHUB_RUN_ID", "")
    c=cfg(); UP=c["upstream"]; fork=c["fork"]; author=c["author"]; prefix=c["branch_prefix"]
    open_cap=int(c["open_cap"]); pushed_tgt=int(c["pushed_target"])
    tok=os.environ.get("PIPELINE_PAT") or os.environ.get("GH_TOKEN")
    if not tok: print("NO TOKEN"); return 1
    os.environ["GH_TOKEN"]=tok
    for _k,_v in (("GIT_AUTHOR_NAME","ginux-watch-agent"),("GIT_AUTHOR_EMAIL","actions@users.noreply.github.com"),("GIT_COMMITTER_NAME","ginux-watch-agent"),("GIT_COMMITTER_EMAIL","actions@users.noreply.github.com")):
        os.environ.setdefault(_k,_v)
    opened=open_refs(tok,UP,author)
    pushed=fork_branches(tok,fork,prefix)
    reserves=[b for b in pushed if b not in opened and is_reserve(tok,UP,fork,b)]
    stk=stock_packages(c["stock_dir"],prefix,pushed)
    p=plan(len(opened),reserves,stk,open_cap,pushed_tgt)
    print(json.dumps(p))
    if "--dry-run" in sys.argv: return 0
    for d,b in stk[:len(p["to_push"])]:
        bs=proven_entry(d).get("base_sha")
        if bs and target_changed(d,bs):
            log_decision(d.name,"skipped:stale-reprove"); print("STALE_REPROVE",d.name); continue
        ok=push_pkg(UP,fork,tok,d,b)
        rec={"ts":datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),"event":"push","pushed":b,"pkg":d.name,"ok":ok,"correlation":correlation}
        with open("state/pipeline-log.jsonl","a") as f: f.write(json.dumps(rec)+"\n")
        print("PUSHED" if ok else "SKIP_STALE", b)
    subprocess.run([sys.executable, str(Path(__file__).parent/"reserve-proposals.py")], check=False)
    subprocess.run([sys.executable, str(Path(__file__).parent/"verify-proposals.py")], check=False)
    subprocess.run([sys.executable, str(Path(__file__).parent/"rebase-reserves.py")], check=False)
    subprocess.run([sys.executable, str(Path(__file__).parent/"ensure-pr-text.py")], check=False)
    if len(reserves) < pushed_tgt and not stk:
        trigger_harvest("hafid-logic/ginux-watch")
    maybe_dispatch_prover("hafid-logic/ginux-watch")
    return 0

if __name__=="__main__":
    sys.exit(main())
