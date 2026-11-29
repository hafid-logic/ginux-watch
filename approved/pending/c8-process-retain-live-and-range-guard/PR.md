### What
Pins PipeSpace::retain: a live in-range pipe has its end count incremented, while an out-of-range pipe id is a safe no-op.

### Why it matters
Weakening the range guard (< to <=) or the conjunction (&& to ||) indexes past the pipe array on an out-of-range id, panicking the mirror loop.

### Mutation evidence
Targeted mutants op2val-1315c18 and op2val-1315c26 survive the existing suite; this test kills both by retaining an out-of-range id and asserting no panic and no count change.

Spec-Ref: pipe end retention contract (live in-range increment, out-of-range safe no-op)

Spec-Ref: pipe end retention contract (live in-range increment, out-of-range safe no-op)

Prepared with AI assistance; reviewed by me.