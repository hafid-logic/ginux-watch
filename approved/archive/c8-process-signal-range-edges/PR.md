### What
set_signal_action rejects 0 and >64, admits exactly 64, keeps unblockable 9 denied.

### Why it matters
Existing tests use 10/13/9 only; zero guard and upper bound unpinned.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| `signal == 0 ||` -> `&&` | PASS (survives) | FAIL (killed) |
| `signal > MAX_SIGNAL` -> `==` | PASS (survives) | FAIL (killed) |

Baseline: PASS. Reproduce: `cargo test -p ginux-process --lib signal_action_range_edges`.

Spec-Ref: docs/abi-contract-coverage.md

Prepared with AI assistance; reviewed by me.
