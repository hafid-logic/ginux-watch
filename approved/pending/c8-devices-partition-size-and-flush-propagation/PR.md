### What
Pins two partition behaviors: `size()` returns the configured partition
length (never the backend length nor a constant), and `flush()` reaches the
backend while open but returns `Closed` afterwards. An empty partition is
rejected outright with `OutOfRange`.

### Why it matters
Callers size I/O against `size()`; constant-folding it to 0 or 1 silently
truncates or misreports capacity. A `flush()` that always returns `Ok`
would hide backend errors and skip the closed-state guard. Existing tests
exercise confinement and read-only policy but never assert `size()`, the
empty-partition rejection, nor a post-close flush.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| `size -> 0` | PASS (survives) | FAIL (killed) |
| `size -> 1` | PASS (survives) | FAIL (killed) |
| `flush -> Ok(())` | PASS (survives) | FAIL (killed) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-devices --lib partition_size_reports_len`.

Spec-Ref: block partition contract (capacity reporting, flush durability semantics)

Prepared with AI assistance; reviewed by me.