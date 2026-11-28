#!/usr/bin/env python3
"""gen-index — INDEX.md is a GENERATED view of the queue (phase-14).
Never hand-edited. Renders: queue (top candidates), active task leases,
stock (pending awaiting proof), proven-not-pushed, pushed-reserves (fork
branches ahead of upstream main), open PRs. Unmeasurable live fields are
written as "غير مقاس" instead of guesses."""
import json, os, subprocess, datetime
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "team/tasks/INDEX.md"

def gh_json(args):
    try:
        r = subprocess.run(["gh"] + args, capture_output=True, text=True,
                           cwd=str(ROOT), timeout=45)
        if r.returncode == 0 and r.stdout.strip():
            return json.loads(r.stdout)
    except Exception:
        pass
    return None

def main():
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    proven = json.loads((ROOT / "state/proven.json").read_text()) if (ROOT / "state/proven.json").exists() else {}
    try:
        cands = json.loads((ROOT / "state/author-candidates.json").read_text())
        cands = cands.get("candidates", cands)
    except Exception:
        cands = []
    cands = sorted(cands, key=lambda c: c.get("score", 0), reverse=True)
    try:
        leases = json.loads((ROOT / "team/tasks/leases.json").read_text())
    except Exception:
        leases = {}
    active = {k: v for k, v in leases.items() if v.get("status") == "active"}
    pending = sorted(p.name for p in (ROOT / "approved/pending").iterdir() if p.is_dir())
    pushed_log = []
    log = ROOT / "state/pipeline-log.jsonl"
    if log.exists():
        for line in log.read_text().splitlines():
            try:
                r = json.loads(line)
            except Exception:
                continue
            if (r.get("event") == "push" or "pushed" in r) and r.get("ok"):
                pushed_log.append(r.get("branch", ""))
    fork_branches = gh_json(["api", "repos/hafid-logic/ginux/branches?per_page=100",
                             "--jq", "[.[] | select(.name | startswith(\"tests/\"))] | length"])
    open_prs = gh_json(["api", "repos/gmkurtzer/ginux/pulls?state=open&per_page=100",
                        "--jq", "[.[] | select(.user.login == \"hafid-logic\")] | length"])
    fb = str(fork_branches) if fork_branches is not None else "غير مقاس"
    op = str(open_prs) if open_prs is not None else "غير مقاس"
    prov = [k for k, v in proven.items() if isinstance(v, dict) and v.get("proven")]
    lines = []
    lines.append("# Task index — contribution pipeline (phase-14, GENERATED — do not edit)")
    lines.append("")
    lines.append("Rendered %s by team/scripts/gen-index.py. Cap: 5 open upstream PRs." % now)
    lines.append("Invariant: open(5) + pushed-reserve(5) = 10. Zero-wait sessions.")
    lines.append("")
    lines.append("## QUEUE (top harvest candidates, task-level)")
    for c in cands[:5]:
        lines.append("- %s:%s (score %s, %s ready mutants)" % (
            c.get("crate", "?"), c.get("function", "?"),
            c.get("score", "?"), c.get("ready_count", "?")))
    lines.append("")
    lines.append("## ACTIVE TASK LEASES")
    if active:
        for k, v in sorted(active.items()):
            lines.append("- %s [%s] leased %s by %s" % (k, v.get("crate", ""), v.get("leased_utc"), v.get("agent")))
    else:
        lines.append("- (none)")
    lines.append("")
    lines.append("## STOCK (approved/pending, awaiting runner proof)")
    for p in pending:
        lines.append("- %s%s" % (p, " (proven locally)" if proven.get(p, {}).get("proven") else ""))
    lines.append("")
    lines.append("## PROVEN (runner-approved)")
    lines.append("- total: %d" % len(prov))
    lines.append("")
    lines.append("## PUSHED RESERVES (fork branches, ready for owner to open)")
    lines.append("- fork tests/* branches: %s | our open upstream PRs: %s | logged pushes: %d" % (fb, op, len(pushed_log)))
    lines.append("")
    with OUT.open("w") as f:
        f.write("\n".join(lines) + "\n")
    print("INDEX.md regenerated (%d lines)" % len(lines))

if __name__ == "__main__":
    main()
