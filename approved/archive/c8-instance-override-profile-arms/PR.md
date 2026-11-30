### What
Table-driven pin of the execution.profile arms (security/balanced/performance) and dispatch-control paranoid/selective; bogus values rejected.

### Why it matters
Each match arm is an operator-facing gate; deleting one silently ignores the override. Existing override tests never exercise these five arms.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| delete `b"security"` arm | PASS (survives) | FAIL (killed) |
| delete `b"performance"` arm | PASS (survives) | FAIL (killed) |
| delete `b"paranoid"` arm | PASS (survives) | FAIL (killed) |

Baseline: PASS. Reproduce: `cargo test -p ginux-instance --lib override_profile_and_dispatch`.

Prepared with AI assistance; reviewed by me.
