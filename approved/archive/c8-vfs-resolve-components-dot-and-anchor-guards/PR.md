### What
Pins the path-walking contract of `resolve_components`: dot segments are
skipped without a lookup, every component is anchored behind exactly one
root slash, and a NUL byte anywhere fails closed with `InvalidPath`.

### Why it matters
Dropping the dot-skip arm or widening the root-anchor comparison makes
every ordinary path miss the directory lookup (or double the root slash),
and removing the NUL guard lets invalid paths reach the node walk. The
existing suite never drives these guards.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| delete dot-skip arm | PASS (survives) | FAIL (killed) |
| root anchor `> 1` -> `>= 1` | PASS (survives) | FAIL (killed) |
| delete NUL guard | PASS (survives) | FAIL (killed) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-vfs --lib resolve_components_walks_dots_and_root_exactly`.

Spec-Ref: crates/ginux-vfs/src/lib.rs resolve_components - harvest T-live score 24, 4 live mutants; single walking contract, 3 same-behavior guards

Prepared with AI assistance; reviewed by me.
