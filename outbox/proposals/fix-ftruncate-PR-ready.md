## fix(init): judge ftruncate and fallocate against the write-deny list

**Branch:** `fix/init-ftruncate-fallocate-write-deny` @ 64268f38 (base upstream main 8fdf4e45, ahead_by=1)
**Open link (owner only, R1):** https://github.com/gmkurtzer/ginux/compare/main...hafid-logic:fix/init-ftruncate-fallocate-write-deny?expand=1

### PR title (copy)
fix(init): judge ftruncate and fallocate against the write-deny list

### PR body (copy)
The open-time write judgment only fires for write flags, so an O_RDONLY descriptor — inherited, reopened through /proc/self/fd, or opened before a deny rule existed — passes it. That is why futimens, fsetxattr and fremovexattr judge the descriptor's instance path per call: the descriptor, not the open flags, names the file being changed.

ftruncate (77) and fallocate (285) change the file's data through the same descriptor but were admitted by fd range only: a workload could open a denied path O_RDONLY and truncate it to zero or extend it, while truncate(path) and the metadata calls on the same descriptor were denied. Both now route through native_fd_write_denied, exactly like 190/199; allowed paths and empty deny lists keep their behavior.

The metadata-deny fixture proves fail-then-pass: ftruncate/fallocate on the denied descriptor return EPERM (they succeeded before); the same calls on an allowed descriptor still return 0.

Runners: fork check.yml (static-and-unit, launch-integration) on the branch; Rocky VM/macOS full matrix runs on this PR.

Spec-Ref: docs/gate-9.75-instance-specification.md
Prepared with AI assistance; reviewed by me.
