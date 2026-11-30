### What
Pins validate_policy_path: a policy path with a trailing slash, a double slash, or a dot component is rejected, while a clean multi-component path is accepted.

### Why it matters
Weakening the length guard or the separator split admits malformed policy paths, undermining path-based confinement.

### Mutation evidence
Targeted mutants op2val-2094c20 and op2val-2097c41 survive the existing suite; this test kills them by asserting rejection of trailing/double/dot forms and acceptance of a clean path.

Spec-Ref: policy path validation (no trailing/double/dot components, clean paths admitted)

Prepared with AI assistance; reviewed by me.
