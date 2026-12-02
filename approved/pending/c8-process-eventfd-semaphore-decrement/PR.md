### What
Pins EventFd semaphore read: each read consumes exactly one count and the fourth read on a 3-count descriptor blocks.

### Why it matters
The decrement is the semaphore contract; incrementing or dividing leaves the counter nonzero and silently admits extra reads. Existing tests use non-semaphore mode only.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| `counter -= 1` -> `+= 1` | PASS (survives) | FAIL (killed) |
| `counter -= 1` -> `/= 1` | PASS (survives) | FAIL (killed) |

Baseline: PASS. Reproduce: `cargo test -p ginux-process --lib eventfd_semaphore_read`.

Spec-Ref: docs/abi-contract-coverage.md

Prepared with AI assistance; reviewed by me.
