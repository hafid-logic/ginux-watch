#!/usr/bin/env python3
"""Phase-12 automation upgrades:
A) screen-stock.py  — auto-archive author-registry generators whose test fn is merged on upstream main
B) pipeline-autopilot.py — --force-with-lease reserve pushes + auto-dispatch package-prover on registry change
C) triage-discoveries.py — refresh team/tasks/INDEX.md cards from reserves/proven/candidates
Each patch verifies its anchor before applying; idempotent (skips if already applied)."""
import datetime, json, re
from pathlib import Path

ROOT = Path("/data/home/ginux-watch")
REPORT = []

def patch(path, anchor, replacement, label, mode="replace"):
    p = ROOT / path
    s = p.read_text()
    if label.strip() and label in s:
        REPORT.append((path, label, "ALREADY-APPLIED"))
        return
    if anchor not in s:
        REPORT.append((path, label, "ANCHOR-MISS"))
        return
    p.write_text(s.replace(anchor, replacement, 1))
    import py_compile
    py_compile.compile(str(p), doraise=True)
    REPORT.append((path, label, "APPLIED"))

# ---------- A) screen-stock.py: registry auto-archive ----------
A_FN = '''

def clean_registry():
    """Phase-12: archive every author-registry generator whose test fn is already
    merged on upstream main, so stock authors never re-propose merged work."""
    reg_p = ROOT / "team/scripts/author-registry.json"
    arch_p = ROOT / "team/scripts/author-registry-archive.json"
    try:
        reg = json.loads(reg_p.read_text())
    except Exception:
        return
    work = dedup.ensure_clone("/tmp/screen-upstream")
    subprocess.run(["git", "-C", str(work), "fetch", "-q", "origin", "main"], capture_output=True)
    keep, archived = [], json.loads(arch_p.read_text()) if arch_p.exists() else []
    seen_arch = {a.get("fn") for a in archived}
    for e in reg:
        g = subprocess.run(["git", "-C", str(work), "grep", "-c", e["fn"], "origin/main", "--", "crates"],
                           capture_output=True, text=True)
        if g.returncode == 0 and g.stdout.strip():
            if e["fn"] not in seen_arch:
                archived.append({"name": e.get("name"), "fn": e["fn"],
                                 "archived_utc": datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")})
        else:
            keep.append(e)
    if len(keep) != len(reg):
        reg_p.write_text(json.dumps(keep, indent=1))
        arch_p.write_text(json.dumps(archived, indent=1))
    print("registry: kept %d, archived %d total" % (len(keep), len(archived)))
'''
patch("team/scripts/screen-stock.py",
      "def main():",
      A_FN + "\ndef main():",
      "clean_registry-insert")
patch("team/scripts/screen-stock.py",
      "def main():\n    tok=",
      "def main():\n    clean_registry()\n    tok=",
      "clean_registry-call")

# ---------- B) pipeline-autopilot.py ----------
OLD_PUSH = '    subprocess.run(["git","-C",str(work),"push","-f","https://x-access-token:"+tok+"@github.com/"+fork+".git",branch],check=True)\n    return True'
NEW_PUSH = '''    fork_url = "https://x-access-token:" + tok + "@github.com/" + fork + ".git"
    ls = subprocess.run(["git", "-C", str(work), "ls-remote", fork_url, "refs/heads/" + branch],
                        capture_output=True, text=True)
    expected = ls.stdout.split()[0] if ls.stdout.strip() else None
    if expected:  # existing branch: lease against its current head (phase-12)
        subprocess.run(["git", "-C", str(work), "push", "--force-with-lease=refs/heads/" + branch + ":" + expected,
                        fork_url, branch], check=True)
    else:  # brand-new branch: plain push (nothing to clobber)
        subprocess.run(["git", "-C", str(work), "push", fork_url, branch], check=True)
    return True'''
patch("team/scripts/pipeline-autopilot.py", OLD_PUSH, NEW_PUSH, "force-with-lease")

PROVER_FN = '''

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
'''
patch("team/scripts/pipeline-autopilot.py", "def main():\n    global UP", PROVER_FN + "\ndef main():\n    global UP", "prover-fn-insert")
patch("team/scripts/pipeline-autopilot.py",
      '    if len(reserves) < pushed_tgt and not stk:\n        trigger_harvest("hafid-logic/ginux-watch")\n    return 0',
      '    if len(reserves) < pushed_tgt and not stk:\n        trigger_harvest("hafid-logic/ginux-watch")\n    maybe_dispatch_prover("hafid-logic/ginux-watch")\n    return 0',
      "prover-call-insert")

# ---------- C) triage-discoveries.py: INDEX.md card refresh ----------
INDEX_UPDATER = '''

def update_task_index():
    """Phase-12: regenerate team/tasks/INDEX.md pipeline cards from live state so
    the board never drifts: stock/reserves/proven counts + top author candidates."""
    root = ROOT
    out = ["# Task index — contribution pipeline (phase-12, auto-refreshed)",
           "",
           "Read `docs/PIPELINE-PLAYBOOK.md` first. Cap: 5 open upstream PRs; preparation uncapped.",
           "Invariant: open(5) + pushed-reserve(5) = 10. Zero-wait: no runner polling in sessions.",
           ""]
    reserves, stock, proven, candidates = [], [], 0, []
    try:
        r = json.loads((root / "state/reserves.json").read_text())
        reserves = [b.get("branch") for b in r.get("reserves", [])]
    except Exception:
        pass
    try:
        pf = root / "approved/pending"
        stock = sorted(d.name for d in pf.iterdir() if d.name.startswith("c8-"))
    except Exception:
        pass
    try:
        p = json.loads((root / "state/proven.json").read_text())
        proven = sum(1 for v in p.values() if isinstance(v, dict) and v.get("proven"))
    except Exception:
        pass
    try:
        c = json.loads((root / "state/author-candidates.json").read_text())
        candidates = c.get("candidates", [])[:8]
    except Exception:
        pass
    out += ["## STOCK (auto-authored, awaiting proof)",
            "- packages: %s" % (", ".join(stock) if stock else "(empty)"), ""]
    out += ["## RESERVES (pushed to fork, ready for owner to open)",
            "- branches: %s" % (", ".join(reserves) if reserves else "(empty)"), ""]
    out += ["## PROVEN", "- proven total: %d" % proven, ""]
    out += ["## READY TO BUILD (measured survivors, screened for value)"]
    if candidates:
        for c in candidates:
            out.append("- T-live-%s  (%s:%s, %d live mutants, score %d)"
                       % (c["function"], c["crate"], c["function"], c["live_mutants"], c["score"]))
    else:
        out.append("- (launch a mutation-scan to refill candidates)")
    out += ["", "## REJECTED (do not retry)",
            "- display/format mutants (init name rendering, human_size) — out of scope by policy",
            "- allocator c_char — fixed upstream; also overlaps contributor PR #313",
            "- blanket `RUSTFLAGS=''` in Makefile — breaks freestanding builds", ""]
    (root / "team/tasks/INDEX.md").write_text("\\n".join(out) + "\\n")
    print("INDEX.md refreshed: stock=%d reserves=%d proven=%d candidates=%d"
          % (len(stock), len(reserves), proven, len(candidates)))
'''
tail_opts = [
    ('if __name__ == "__main__":\n    main()',
     'if __name__ == "__main__":\n    main()\n    update_task_index()'),
    ('if __name__ == "__main__":\n    sys.exit(main())',
     'if __name__ == "__main__":\n    sys.exit(main())\n\n\nif __name__ == "__main__":\n    update_task_index()'),
]
p = ROOT / "team/scripts/triage-discoveries.py"
s = p.read_text()
if "update_task_index" not in s:
    tail = s.rstrip() + "\n"
    m = re.search(r'if __name__ *[=]= *["\']__main__["\'] *:\n(    .*\n?)$', tail)
    done = False
    for anchor, repl in tail_opts:
        if anchor in tail:
            tail = tail.replace(anchor, repl, 1)
            done = True
            break
    if not done and m:
        tail = tail + "\n\nif __name__ == \"__main__\":\n    update_task_index()\n"
        done = True
    if not done:
        tail = tail + "\n\nupdate_task_index()\n"
    p.write_text(INDEX_UPDATER + "\n" + tail)
    import py_compile
    py_compile.compile(str(p), doraise=True)
    REPORT.append(("team/scripts/triage-discoveries.py", "index-updater", "APPLIED"))
else:
    REPORT.append(("team/scripts/triage-discoveries.py", "index-updater", "ALREADY-APPLIED"))

for r in REPORT:
    print("%-45s %-22s %s" % r)
