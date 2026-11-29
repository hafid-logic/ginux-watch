### What
Pins the CREATE and METADATA syscall classes of `descriptor_required_rights`:
write-style calls (22, 436, ...) require CREATE, metadata calls (5, 451, ...)
require METADATA, and neither class leaks into the other.

### Why it matters
Deleting either match arm silently demotes those syscalls to the READ
default, so unprivileged reads would satisfy creation or metadata mutation
at the descriptor-table boundary. The mmap guard is pinned by an earlier
package but these two number classes are not exercised anywhere.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| delete arm `22\|32\|...\|436 => CREATE` | PASS (survives) | FAIL (killed) |
| delete arm `5\|8\|...\|451 => METADATA` | PASS (survives) | FAIL (killed) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-fs-policy --lib descriptor_rights_pin_create`.

Spec-Ref: descriptor-table authority: syscall-class to required-rights mapping (CREATE/METADATA classes)
