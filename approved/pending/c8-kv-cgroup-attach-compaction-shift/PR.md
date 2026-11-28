### What
Pins the membership compaction loop in `CgroupFs::attach`: moving a middle member out of a group shifts the tail down without leaving holes or duplicating entries, and repeated moves preserve order.

### Why it matters
cgroup.procs is read by userspace to enumerate members. A broken shift (`index + 1` -> `* 1`, `<` -> `<=`, or `+=` -> `*=`) leaves stale pids, skips members, or corrupts the count. The existing attach test moves a single-member group only, so the compaction arithmetic is never exercised with a tail.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| shift `index + 1` -> `index * 1` | PASS (survives) | FAIL (killed) |
| loop `<` -> `<=` | PASS (survives) | FAIL (killed) |
| `index += 1` -> `index *= 1` | PASS (survives) | FAIL (killed) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-kernel-views --lib cgroup_attach_compacts_source`.

Spec-Ref: cgroup v2 single-membership semantics (cgroup.procs compaction)

Prepared with AI assistance; reviewed by me.