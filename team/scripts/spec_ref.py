"""Spec-Ref injection — idempotent + SINGLE_SPEC_REF_GATE (phase 24)."""
import re
DEFAULT_SPEC_REF = {
    "ginux-instance": "docs/gate-9.75-instance-specification.md",
    "ginux-init": "docs/gate-9.75-instance-specification.md",
}
FALLBACK_SPEC_REF = "docs/abi-contract-coverage.md"
FOOTER = "Prepared with AI assistance; reviewed by me."
_SPEC = re.compile(r"(?m)^Spec-Ref:.*$")
_FOOT = re.compile(r"(?m)^Prepared with AI assistance; reviewed by me\.\s*$")
def normalize(body):
    b = _SPEC.sub("", body)
    b = _FOOT.sub("", b)
    return re.sub(r"\n{3,}", "\n\n", b).strip()
def with_spec_ref(body, entry):
    ref = entry.get("spec_ref") or DEFAULT_SPEC_REF.get(entry.get("crate",""), FALLBACK_SPEC_REF)
    nl = chr(10)
    b = normalize(body)
    parts = [b] if b else []
    if ref:
        parts.append("Spec-Ref: " + ref)
    parts.append(FOOTER)
    return (nl + nl).join(parts) + nl
def single_spec_ref_gate(text):
    if text.count("Spec-Ref:") == 0:
        return "MISSING_SPEC_REF"
    if text.count("Spec-Ref:") > 1 or text.count(FOOTER) > 1:
        return "DUPLICATE_SPEC_REF"
    return None
def selftest():
    e = {"spec_ref": "x contract"}
    once = with_spec_ref("### What\nbody", e)
    twice = with_spec_ref(once, e)
    assert twice.count("Spec-Ref:") == 1, twice
    assert twice.count(FOOTER) == 1, twice
    pre = "### What\nb\n\nSpec-Ref: x contract\n\n" + FOOTER
    out = with_spec_ref(pre, e)
    assert out.count("Spec-Ref:") == 1 and out.count(FOOTER) == 1
    assert single_spec_ref_gate(out) is None
    assert single_spec_ref_gate("Spec-Ref: a\nSpec-Ref: b") == "DUPLICATE_SPEC_REF"
    assert single_spec_ref_gate("no ref here") == "MISSING_SPEC_REF"
    d = with_spec_ref("body", {"crate": "ginux-instance"})
    assert d.count("Spec-Ref:") == 1 and single_spec_ref_gate(d) is None
    print("spec_ref selftest: PASS (idempotent + gate)")
    return 0
if __name__ == "__main__":
    import sys
    sys.exit(selftest())
