### What
Pins the guarded `mmap` arm of `descriptor_required_rights`: READ|WRITE is required only when `prot & PROT_WRITE != 0` **and** `flags & MAP_PRIVATE != 0`; either condition alone falls back to the default READ right.

### Why it matters
This guard decides whether a private writable mapping needs write authority on the descriptor. Replacing the guard with `true`, or `&` with `|`, grants write rights for read-only private mappings — a privilege escalation in the policy layer. The existing test pins one positive case only, so the guard mutations survive.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| match guard -> `true` | PASS (survives) | FAIL (killed) |
| guard `&` -> `\|` | PASS (survives) | FAIL (killed) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-fs-policy --lib descriptor_rights_pin_mmap`.

Spec-Ref: mmap(2) PROT_WRITE / MAP_PRIVATE semantics in descriptor authority policy

Prepared with AI assistance; reviewed by me.