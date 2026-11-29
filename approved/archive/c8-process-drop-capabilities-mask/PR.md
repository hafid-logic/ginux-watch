### What
Pins `Credentials::drop_capabilities`: the capability set becomes exactly the keep mask, and dropping with 0 clears all capabilities.

### Why it matters
Privilege drops rely on exact masking; `&=` -> `|=` keeps superuser bits forever and a stubbed body ignores the mask entirely, so a dropped process retains capabilities it must not have. Existing coverage only exercises the post-set_uid zeroing path, so both mutants survive.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| `&=` -> `|=` | PASS (survives) | FAIL (killed: u64::MAX kept) |
| stub body (mask ignored) | PASS (survives) | FAIL (killed) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-process --lib drop_capabilities_keeps`.

Spec-Ref: capability masking contract (exactly the keep mask)