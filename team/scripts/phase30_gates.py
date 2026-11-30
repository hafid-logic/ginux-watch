#!/usr/bin/env python3
"""phase30_gates — codified lessons of PR #432 (owner directive 2026-11-30).
G1 SINGLE_COMMIT_GATE: candidate branch must be exactly ahead_by==1 vs upstream main.
G2 PRESERVE_FIX_RESERVES: fix/* blocks in RESERVES.md survive bot refresh; archived
   only when merged on upstream main.
G3 EXACT_HEAD_SHA_AND_CI_GATE: proposal SHA == live fork head; check.yml success on
   that head; Spec-Ref exactly once; R2 line exactly once.
G4 FIX_SYMMETRY_AND_ERRNO_CONTRACT: fix proposals must document control symmetry,
   policy-vs-kernel errno distinction, and fail-then-pass evidence.
--selftest runs offline fixtures (no network)."""
import re, sys

R2 = "Prepared with AI assistance; reviewed by me."

def g1_single_commit(ahead_by):
    return (ahead_by == 1, "OK" if ahead_by == 1 else "MULTI_COMMIT_BRANCH")

def g3_head_sha_ci(proposal_text, live_head, ci_conclusion):
    problems = []
    shas = re.findall(r"\b[0-9a-f]{8,40}\b", proposal_text)
    if not any(live_head.startswith(s) or s.startswith(live_head[:8]) for s in shas):
        problems.append("NO_STALE_SHA")
    if ci_conclusion != "success":
        problems.append("CI_NOT_GREEN")
    if proposal_text.count("Spec-Ref:") != 1:
        problems.append("SPEC_REF_COUNT")
    if proposal_text.count(R2) != 1:
        problems.append("R2_COUNT")
    return (not problems, problems or ["OK"])

def g4_fix_contract(text):
    problems = []
    if not re.search(r"control symmetry|O_RDONLY.*O_WRONLY|symmetric", text, re.I):
        problems.append("MISSING_CONTROL_SYMMETRY")
    if not re.search(r"EPERM|EACCES", text) or not re.search(r"EINVAL|EBADF", text):
        problems.append("MISSING_ERRNO_DISTINCTION")
    if not re.search(r"fail.then.pass|before.*after|pre.fix.*post.fix", text, re.I | re.S):
        problems.append("MISSING_FAIL_THEN_PASS")
    return (not problems, problems or ["OK"])

def g2_preserve_fix_blocks(old_reserves_md, new_reserves_md):
    """Bot refresh must keep every fix/* block unless explicitly archived."""
    blocks = re.findall(r"(?ms)^## fix/.*?(?=^## |\Z)", old_reserves_md)
    out = new_reserves_md
    for b in blocks:
        head = b.split("\n", 1)[0]
        if head not in out:
            out = out.rstrip() + "\n\n" + b.rstrip() + "\n"
    return out

def selftest():
    ok, why = g1_single_commit(1); assert ok, why
    ok, why = g1_single_commit(2); assert not ok and why == "MULTI_COMMIT_BRANCH"
    txt = "head deadbeef12345678\nSpec-Ref: docs/x.md\n" + R2 + "\n"
    ok, p = g3_head_sha_ci(txt, "deadbeef1234567890", "success"); assert ok, p
    ok, p = g3_head_sha_ci(txt, "ffffffff0000000000", "success"); assert "NO_STALE_SHA" in p
    ok, p = g3_head_sha_ci(txt, "deadbeef1234567890", "failure"); assert "CI_NOT_GREEN" in p
    ok, p = g3_head_sha_ci(txt + "Spec-Ref: y\n", "deadbeef1234567890", "success"); assert "SPEC_REF_COUNT" in p
    good = "Control Symmetry: O_RDONLY denied vs O_RDONLY allowed controls; EPERM policy vs EINVAL/EBADF kernel; fail-then-pass proven pre-fix/post-fix."
    ok, p = g4_fix_contract(good); assert ok, p
    ok, p = g4_fix_contract("nothing here"); assert len(p) == 3, p
    old = "# Reserves\n\n## fix/a @ abc\nbody-a\n\n## tests/b\nbody-b\n"
    new = "# Reserves\n\n## tests/c\nbody-c\n"
    merged = g2_preserve_fix_blocks(old, new)
    assert "## fix/a @ abc" in merged and "body-a" in merged and "## tests/c" in merged
    print("phase30_gates selftest: PASS (G1 x2, G3 x4, G4 x2, G2 x1)")
    return 0

if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
