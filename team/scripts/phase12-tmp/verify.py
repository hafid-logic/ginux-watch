#!/usr/bin/env python3
"""Fast local gate: for each batch entry on CURRENT origin/main —
baseline green with new test; each mutant survives existing suite AND is killed
by the new test (single full-suite run per mutant distinguishes both)."""
import json, re, subprocess, sys
from pathlib import Path

U = Path("/tmp/author-upstream")
BATCH = json.load(open("batch.json"))
ONLY = sys.argv[1] if len(sys.argv) > 1 else None

def run(cmd, timeout=300):
    return subprocess.run(cmd, cwd=str(U), capture_output=True, text=True, timeout=timeout)

def reset():
    run(["git", "-C", str(U), "checkout", "-q", "-B", "workbase", "origin/main"])
    run(["git", "-C", str(U), "reset", "--hard", "-q", "origin/main"])
    run(["git", "-C", str(U), "clean", "-fdq"])

def insert_index(src, anchor_fn):
    m = re.search(r'#\[test\]\s*\n(\s*)fn\s+' + re.escape(anchor_fn) + r'\b', src)
    if not m:
        return None
    return src.rfind('\n', 0, m.start())

def cargo(crate, args):
    env = {k: v for k, v in __import__('os').environ.items()}
    env["RUSTFLAGS"] = ""
    return subprocess.run(["cargo", "test", "-p", crate, "--lib"] + args,
                          cwd=str(U), capture_output=True, text=True, timeout=420, env=env)

def failed_tests(out):
    names = re.findall(r'test (\S+) \.\.\. FAILED', out)
    return [n.rsplit("::", 1)[-1] for n in names]

results = []
for e in BATCH:
    if ONLY and e["crate"] != ONLY:
        continue
    rec = {"name": e["name"], "crate": e["crate"], "baseline": None, "mutants": []}
    reset()
    f = U / e["file"]
    s = f.read_text()
    if e["fn"] in s:
        rec["baseline"] = "FN-ALREADY-ON-MAIN"; results.append(rec); continue
    i = insert_index(s, e["insert_before_test"])
    if i is None:
        rec["baseline"] = "NO-ANCHOR:" + e["insert_before_test"]; results.append(rec); continue
    s_new = s[:i] + "\n" + e["test"] + s[i:]
    f.write_text(s_new)
    r = cargo(e["crate"], [e["filter"]])
    ok = "test result: ok" in r.stdout and e["fn"] in r.stdout
    rec["baseline"] = "OK" if ok else "FAIL:" + (r.stdout[-400:] + r.stderr[-300:]).replace("\n", " | ")
    for mu in e["mutants"]:
        mrec = {"name": mu["name"]}
        reset()
        s = f.read_text()
        ctx = mu.get("context")
        if ctx:
            cnt = s.count(ctx)
            if cnt != 1 or mu["old"] not in ctx:
                mrec["verdict"] = f"ANCHOR-CTX-{cnt}"
                rec["mutants"].append(mrec); continue
            s2 = s.replace(ctx, ctx.replace(mu["old"], mu["new"]))
        else:
            cnt = s.count(mu["old"])
            if cnt != 1:
                mrec["verdict"] = f"ANCHOR-COUNT-{cnt}"
                rec["mutants"].append(mrec); continue
            s2 = s.replace(mu["old"], mu["new"])
        i2 = insert_index(s2, e["insert_before_test"])
        s2 = s2[:i2] + "\n" + e["test"] + s2[i2:]
        f.write_text(s2)
        try:
            r = cargo(e["crate"], [])
        except subprocess.TimeoutExpired:
            mrec["verdict"] = "TIMEOUT"; rec["mutants"].append(mrec); continue
        if "error[" in r.stderr or "could not compile" in r.stderr:
            mrec["verdict"] = "COMPILE-FAIL"
        else:
            failed = failed_tests(r.stdout)
            suite_green_but_ours = (r.stdout.count("FAILED") == 0)  # mutant live, test did not kill
            if any(e["fn"] in x for x in failed) and len(failed) == 1:
                mrec["verdict"] = "LIVE+KILLED"
            elif not failed and "test result: ok" in r.stdout:
                mrec["verdict"] = "LIVE-NOT-KILLED"
            elif failed and any(e["fn"] in x for x in failed):
                mrec["verdict"] = "KILLED+BROKE-OTHERS:" + ",".join(failed[:4])
            elif failed:
                mrec["verdict"] = "DEAD(killed-by-existing):" + ",".join(failed[:4])
            else:
                mrec["verdict"] = "UNKNOWN:" + r.stdout[-200:].replace("\n", " | ")
        rec["mutants"].append(mrec)
    results.append(rec)

json.dump(results, open("verify-results-%s.json" % (ONLY or "all"), "w"), indent=1)
for rec in results:
    print("==", rec["name"], "baseline:", rec["baseline"] if rec["baseline"] == "OK" else str(rec["baseline"])[:160])
    for m in rec["mutants"]:
        print("   ", m["name"], "->", m["verdict"][:150])
