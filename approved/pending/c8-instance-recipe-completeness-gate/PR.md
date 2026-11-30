### What
Recipe completeness is demanded only when a version is present; a bare config parses with defaults, and a version without catalog fails.

### Why it matters
The existing partial-recipe test removes only the default; the no-version path and the missing-catalog path are unpinned, so an always-on gate or a zeroed catalog bit survives.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| `seen & VERSION_BIT` -> `seen | VERSION_BIT` | PASS (survives) | FAIL (killed) |
| `CATALOG_BIT 1 << 37` -> `1 >> 37` | PASS (survives) | FAIL (killed) |

Baseline: PASS. Reproduce: `cargo test -p ginux-instance --lib recipe_completeness_gates`.

Prepared with AI assistance; reviewed by me.
