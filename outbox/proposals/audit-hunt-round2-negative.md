# fix-hunt round 2 (phase 29) — negative results, budget 5 calls

Base: upstream 8fdf4e45. Axes checked (code-read MEASURED, no runtime):

## fd-directed writes: pwrite64(18)/pwritev(296)/pwritev2(328)/sendfile(40)/splice(275)/copy_file_range(326)
NO parity bug. Unlike futimens/fsetxattr (which act on O_RDONLY descriptors),
these calls require a write-open file description kernel-side; an O_RDONLY fd
fails EBADF/EINVAL before any policy question. The open-time write judgment
(main.rs L8564-8575, L8634) already denies write-flag opens on denied paths,
and the /proc/self/fd reopen path re-judges write flags (L8742-8756).
pwrite64 admission at L12275 (fd range + size cap) is therefore sufficient.
The ftruncate/fallocate fix (phase 28) remains valid as defense-in-depth for
inherited/pre-policy/proc-reopened write descriptors, matching the metadata model.

## fchmod(91)/fchmodat(268)/fchmodat2(452) vs chmod(90); fchown(93)/fchownat(260)/lchown(94) vs chown(92)
Consistent: 90/268/452 judge setid bits via native_setid_path_denied /
native_at_write_denied (L8767-8781, L8653, L8662); 91 judges fd setid via
native_setid_fd_denied (L14101). chown family is Emulate-only (L10598-10630):
root+valid-args returns 0 without touching ownership (documented no-op contract,
#428 commit message); non-root EPERM. No unjudged sibling found.

## signals: kill(62)/tgkill(234)/tkill(200)/pidfd_send_signal(424)/rt_sigqueueinfo(129)
kill(62) mediated at L10756+: privileged poweroff translation, group selectors
validated against virtual process_group, negative-pid broadcast restricted to
traced tasks. Other signal syscalls route through the contract catalog
(decide_balanced) with pid translation in process_hooks. No isolation bypass
confirmed within budget; deeper rt_sigqueueinfo ucred review deferred.

Conclusion: 0 new confirmed bugs this round; the phase-28 ftruncate/fallocate
parity gap stands as the round's single confirmed finding (branch pushed, CI green pending re-run).


## Contract note
This is a NEGATIVE-RESULTS audit log, not a fix proposal: no src change, no fixture, hence no control symmetry or fail-then-pass applies. Exempt from G4 by kind (audit).
