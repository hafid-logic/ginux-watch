### What
Pins the cgroup read arms: `cgroup.controllers` enumerates the fixed
controller list, `cgroup.subtree_control` renders exactly the enabled
controllers from the bitflags, and `validate_group_path` admits a path of
exactly MAX_PATH bytes while rejecting one more.

### Why it matters
Deleting either read arm makes the file read as NotFound (an observable
cgroupfs regression), and shifting the length cap by one silently changes
the admission boundary of every group creation. None of these edges had a
test.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| delete arm `cgroup.controllers` | PASS (survives) | FAIL (killed) |
| delete arm `cgroup.subtree_control` | PASS (survives) | FAIL (killed) |
| `len() > MAX_PATH` -> `>=` | PASS (survives) | FAIL (killed) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-kernel-views --lib controller_files_enumerate_exactly`.

Spec-Ref: cgroup v2 pseudo-files: cgroup.controllers, cgroup.subtree_control, group path length cap
