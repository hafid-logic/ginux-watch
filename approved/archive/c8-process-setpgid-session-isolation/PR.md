### What
setpgid may join only a group held by an occupied task in the SAME session; cross-session and unoccupied group ids are denied; own-pid control stays valid.

### Why it matters
Existing job-control tests pin the happy path and parent permission; the group-exists membership predicate (occupancy + session equality) is unpinned, so loosening either conjunct survives. Fresh scan on 8fdf4e45 proves both arms survive (SEMANTIC_R3 warning overridden per architect decision).

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| `occupied &&` -> `occupied ||` | PASS (survives) | FAIL (killed) |
| `session ==` -> `session !=` | PASS (survives) | FAIL (killed) |

Baseline: PASS. Reproduce: `cargo test -p ginux-process --lib setpgid_group_exists`.

Prepared with AI assistance; reviewed by me.
