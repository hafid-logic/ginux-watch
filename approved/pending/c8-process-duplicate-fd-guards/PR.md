### What
Pins duplicate: a missing non-stdio source fd fails (no fabricated External), an occupied target collides, and a free-target duplicate retains the pipe.

### Why it matters
The stdio-only fallback guard and the collision predicate are unpinned; widening the fallback fabricates descriptors and inverting collision silently overwrites live fds.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| `None if old_fd <= 2` -> `None if true` | PASS (survives) | FAIL (killed) |
| `entry.fd == new_fd` -> `!= new_fd` | PASS (survives) | FAIL (killed) |

Baseline: PASS. Reproduce: `cargo test -p ginux-process --lib duplicate_missing_high`.

Spec-Ref: docs/abi-contract-coverage.md

Prepared with AI assistance; reviewed by me.
