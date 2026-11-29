#!/usr/bin/env python3
"""Script Smoke-Guard (phase 15): fast local gate before any push that touches
team/scripts/*.py. Catches the trivial runner-killer class (SyntaxError via
py_compile; undefined names like the missing `import datetime` via pyflakes;
module crashes via a --help dry run). Target < 0.5s. Exit 1 blocks the push
(.git/hooks/pre-push calls this with the changed script list)."""
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def tracked_py_scripts():
    cmd = ["git", "-C", str(ROOT), "ls-files", "--", "team/scripts/*.py"]
    others = ["git", "-C", str(ROOT), "ls-files", "--others", "--exclude-standard", "--", "team/scripts/*.py"]
    files = []
    for c in (cmd, others):
        out = subprocess.run(c, capture_output=True, text=True)
        files += [l.strip() for l in out.stdout.splitlines() if l.strip().endswith(".py")]
    return sorted(set(files))


def py_compile_check(path):
    r = subprocess.run([sys.executable, "-m", "py_compile", str(path)], capture_output=True, text=True)
    if r.returncode != 0:
        return "SyntaxError: " + (r.stderr.strip().splitlines()[-1] if r.stderr.strip() else "compile failed")
    return None


def pyflakes_check(path):
    # Strict scope: block ONLY undefined names (the missing-`import datetime`
    # class that burned two runner cycles). Unused imports / redefinitions are
    # style notes and never block a push.
    r = subprocess.run([sys.executable, "-m", "pyflakes", str(path)], capture_output=True, text=True)
    if r.returncode == 0:
        return None
    undefined = [l for l in (r.stdout or "").splitlines() if "undefined name" in l]
    if undefined:
        return "pyflakes undefined-name: " + "; ".join(undefined)
    return None


def help_smoke(path):
    # --help executes module top-level + main; runner-env absence
    # (GITHUB_EVENT_PATH, batch.json, network) crashes are context issues, not
    # script rot. The killer class is NameError at runtime — block exactly that.
    try:
        r = subprocess.run(
            [sys.executable, str(path), "--help"],
            capture_output=True, text=True, timeout=2,
        )
    except subprocess.TimeoutExpired:
        return None  # network/env blocking is runner-context, advisory only
    if r.returncode in (0, 2):
        return None  # clean usage exit, or argparse rejecting the flag
    stderr = r.stderr or ""
    if "NameError" in stderr:
        tail = stderr.strip().splitlines()
        return "--help NameError crash: " + (tail[-1] if tail else "traceback")
    return None


def main(argv):
    t0 = time.time()
    files = argv[1:]
    if not files or files == ["--all"]:
        files = tracked_py_scripts()
    bad = [f for f in files if not (f.endswith(".py") and (ROOT / f).exists())]
    if bad:
        print("smoke-guard FAIL: unknown files:", bad)
        return 1
    failures = []
    for f in files:
        p = ROOT / f
        e1 = py_compile_check(p)
        e2 = None if e1 else pyflakes_check(p)
        e3 = None if (e1 or e2) else help_smoke(p)
        errs = [e for e in (e1, e2, e3) if e]
        if errs:
            failures.append((f, errs))
            print("smoke-guard FAIL", f)
            for e in errs:
                print("   ", e)
        else:
            print("smoke-guard OK ", f)
    dt = time.time() - t0
    print("smoke-guard: %d file(s) checked in %.2fs (strict: SyntaxError + undefined names + NameError crash)" % (len(files), dt))
    if not files:
        print("smoke-guard: no team scripts found — nothing to guard")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
