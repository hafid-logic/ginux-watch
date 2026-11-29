### What
Pins `Credentials::set_gid`: root (uid 0) may adopt any gid; an unprivileged caller may only reassert its current gid, and the denial is exactly `ProcessError::PermissionDenied`.

### Why it matters
Stubbing the body drops the denial entirely, and swapping the denial error kind changes the contract API consumers rely on, while every existing caller keeps passing — the gap is invisible without an exact-kind assertion.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| denial kind `PermissionDenied` -> `InvalidState` | PASS (survives) | FAIL (killed) |
| stub body -> `Ok(())` | PASS (survives) | FAIL (killed: no denial) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-process --lib set_gid_allows`.

Spec-Ref: group identity privilege boundary (root or same-gid only, PermissionDenied)