### What
Pins `Credentials::set_gid`: root (uid 0) may adopt any gid; an unprivileged caller may only reassert its current gid and is denied otherwise with PermissionDenied.

### Why it matters
`set_gid` is the group-identity privilege boundary; inverting the uid check lets unprivileged callers adopt arbitrary groups, and stubbing the body drops the denial entirely. The existing suite never calls `set_gid`, so both mutants survive.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| `self.uid != 0` -> `== 0` | PASS (survives) | FAIL (killed: root denied) |
| stub body -> `Ok(())` | PASS (survives) | FAIL (killed: no denial) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-process --lib set_gid_allows`.

Spec-Ref: group identity privilege boundary (root or same-gid only)