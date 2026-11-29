### What
Pins `ProcessTable::views`: occupied tasks are enumerated in slot order into
the caller's buffer, the return value is the exact number written, a shorter
buffer truncates at capacity, and a zero-length buffer yields 0 without
touching anything.

### Why it matters
This is the procfs-style task enumeration path: stubbing the count to 0 or 1
hides live tasks from supervisors, `==` -> `!=` breaks on the very first slot
(always reporting an empty table), and `+=` -> `-=` underflows. No existing
test calls `views`, so every mutation survives.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| scan filter -> `false` (count 0) | PASS (survives) | FAIL (killed) |
| `count == output.len()` -> `!=` | PASS (survives) | FAIL (killed) |
| `count += 1` -> `-=` | PASS (survives) | FAIL (killed: underflow) |
| capacity break removed | PASS (survives) | FAIL (killed: 2-slot buffer) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-process --lib views_fills_capacity`.

Spec-Ref: task enumeration contract (views capacity, exact count, slot order)

Prepared with AI assistance; reviewed by me.