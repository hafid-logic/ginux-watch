### What
Pins `ProcessTable::has_waitable_child`: a live parent reports `true` only
when a direct leader child matching the target exists, `false` for a target
naming no child, and `Err(InvalidState)` once the parent itself is no longer
running.

### Why it matters
The supervision loop maps `false` to `ECHILD`; constant `true` makes every
non-blocking wait spin on phantom children and constant `false` hides real
ones, while losing the parent-liveness guard lets a reaped parent keep
"waiting". No existing test calls this API (wait-by-group exercises `wait`
only), so stubbing and the liveness-guard mutation all survive.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| body -> `Ok(true)` | PASS (survives) | FAIL (killed: missing child reported) |
| body -> `Ok(false)` | PASS (survives) | FAIL (killed: real child hidden) |
| parent guard `!=` -> `==` | PASS (survives) | FAIL (killed: dead parent accepted) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-process --lib has_waitable_child_reports`.

Spec-Ref: wait supervision contract (has_waitable_child ECHILD mapping, parent liveness)

Prepared with AI assistance; reviewed by me.