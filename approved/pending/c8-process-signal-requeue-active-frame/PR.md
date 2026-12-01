### What
A signal arriving during an active handler frame is queued and redelivered after return.

### Why it matters
Corrupting the pending-bit update loses signals silently.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| `pending |= 1 << (s-1)` -> `&=` | PASS (survives) | FAIL (killed) |
| `1 << (s-1)` -> `1 >> (s-1)` | PASS (survives) | FAIL (killed) |

Baseline: PASS. Reproduce: `cargo test -p ginux-process --lib begin_signal_requeues`.

Spec-Ref: docs/abi-contract-coverage.md

Prepared with AI assistance; reviewed by me.
