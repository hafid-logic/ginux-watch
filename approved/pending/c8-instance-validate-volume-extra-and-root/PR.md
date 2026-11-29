### What
Pins validate_volume: a well-formed source:target:mode is accepted, an extra fourth field is rejected, and a root target is rejected with HostAuthority.

### Why it matters
Weakening the extra-field disjunction or the root-target disjunction to conjunctions admits malformed volumes or mounts over the host root, breaking isolation.

### Mutation evidence
Targeted mutants op2val-2213c31 and op2val-2219c9 survive the existing suite; this test kills both by asserting extra-field rejection and root-target HostAuthority.

Spec-Ref: volume mount validation (exact three fields, no host-root target)

Spec-Ref: volume mount validation (exact three fields, no host-root target)

Prepared with AI assistance; reviewed by me.