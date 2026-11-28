### What
Pins the membership compaction loop in `CgroupFs::attach`: moving a middle
member out of a group shifts the tail down without leaving holes or
duplicating entries, and repeated moves preserve order.

### Why it matters
cgroup.procs is read by userspace to enumerate members. A broken shift
(`members[index + 1]` -> `members[index * 1]` self-copies the stale slot)
or a broken loop bound (`<` -> `==` skips the shift entirely) leaves stale
pids in the source group. The existing attach test moves a single-member
group only, so the compaction arithmetic with a tail is never exercised.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| shift `index + 1` -> `index * 1` | PASS (survives) | FAIL (killed) |
| loop `<` -> `==` | PASS (survives) | FAIL (killed) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-kernel-views --lib cgroup_attach_compacts_source`.

Spec-Ref: cgroup v2 single-membership semantics (cgroup.procs compaction)

Prepared with AI assistance; reviewed by me.