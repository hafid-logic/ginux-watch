### What
open without O_CREATE on a missing path fails NotFound; with O_CREATE it succeeds.

### Why it matters
Existing open tests always pair O_CREATE with O_WRITE on fresh paths; the allow_missing gate keyed on O_CREATE is unpinned for read-only opens.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| `flags & O_CREATE` -> `| O_CREATE` | PASS (survives) | FAIL (killed) |
| `flags & O_CREATE` -> `^ O_CREATE` | PASS (survives) | FAIL (killed) |

Baseline: PASS. Reproduce: `cargo test -p ginux-vfs --lib open_without_create`.

Spec-Ref: docs/abi-contract-coverage.md

Prepared with AI assistance; reviewed by me.
