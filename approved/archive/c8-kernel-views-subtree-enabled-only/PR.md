### What
subtree_control lists only enabled controllers (cpu-only stays cpu-only); pids.max remains readable.

### Why it matters
The existing read test enables cpu+pids together, so an always-on PIDS bit is equivalent there; a cpu-only group exposes it. pids.max read arm is unpinned.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| `controllers & PIDS` -> `| PIDS` | PASS (survives) | FAIL (killed) |
| delete `pids.max` read arm | PASS (survives) | FAIL (killed) |

Baseline: PASS. Reproduce: `cargo test -p ginux-kernel-views --lib subtree_control_lists_only`.

Spec-Ref: docs/abi-contract-coverage.md

Prepared with AI assistance; reviewed by me.
