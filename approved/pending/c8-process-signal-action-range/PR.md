### What
set_signal_action rejects signal 0 and >64, admits exactly 64, and keeps unblockable 9 denied.

### Why it matters
Existing tests use signals 10/13/9 only; the zero guard, the upper bound, and the 64 boundary are unpinned, so loosening either comparison survives.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| `signal == 0 ||` -> `&&` | PASS (survives) | FAIL (killed) |
| `signal > MAX_SIGNAL` -> `>=` | PASS (survives) | FAIL (killed) |

Baseline: PASS. Reproduce: `cargo test -p ginux-process --lib signal_action_rejects_zero`.

Spec-Ref: docs/abi-contract-coverage.md

Prepared with AI assistance; reviewed by me.
