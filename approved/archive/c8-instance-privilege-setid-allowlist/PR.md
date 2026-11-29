### What
Pins `InstanceConfig::privilege_setid_denied` as a path allowlist: setuid is
denied unless the path is on `privileges.setuid`, setgid unless on
`privileges.setgid`, boundaries are component-aware (`/bin/su-x` != `/bin/su`),
and denying requires that the operation was actually requested.

### Why it matters
This predicate gates every setuid/setgid syscall: constant `true` locks down
all setid, constant `false` opens every path, `&&` -> `||` inside a clause
denies unset operations, and `||` -> `&&` between clauses lets a setgid
allowed-path bypass a setuid denial. Existing tests only round-trip empty
privilege lists, so every mutation in this predicate survives.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| body -> `true` | PASS (survives) | FAIL (killed: allowed path denied) |
| body -> `false` | PASS (survives) | FAIL (killed: denied path allowed) |
| clause `&&` -> `||` (setuid) | PASS (survives) | FAIL (killed) |
| clauses `||` -> `&&` | PASS (survives) | FAIL (killed) |
| delete `!` (setuid clause) | PASS (survives) | FAIL (killed) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-instance --lib privilege_setid_denial`.

Spec-Ref: privilege setuid/setgid path allowlist denial semantics

Prepared with AI assistance; reviewed by me.