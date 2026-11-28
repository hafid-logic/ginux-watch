### What
Pins the write boundary of overlay files: a write whose end offset equals
FILE_SIZE exactly is admitted and reports the written length, while a write
that would end one byte past the limit fails closed with FileTooLarge.

### Why it matters
Shifting the comparison to `>=` rejects every full-size file and to `==`
disables the bound entirely (the next write slices past the backing array
and panics). The existing write tests stop short of the exact boundary, so
both mutations survive today.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| `end > FILE_SIZE` -> `>=` | PASS (survives) | FAIL (killed) |
| `end > FILE_SIZE` -> `==` | PASS (survives) | FAIL (killed) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-vfs --lib write_enforces_the_exact_file_size_boundary`.

Spec-Ref: vfs overlay write path: exact FILE_SIZE admission boundary
