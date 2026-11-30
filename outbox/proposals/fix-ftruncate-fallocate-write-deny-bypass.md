# fix proposal — ftruncate/fallocate bypass the filesystem write-deny list

Status: PROPOSAL ONLY (R1 — no src change pushed; owner decides).
Base: upstream main 8fdf4e45 (post #428/#429/#431). Classification: sensitive (policy bypass); no public exploit detail beyond this private repo note.

## 1. Exact location
- `crates/ginux-init/src/main.rs`
  - L12283: `77 => registers.rdi < INSTANCE_NULL_FD as u64` — ftruncate admission checks ONLY the fd range.
  - L12294-12298: `285 => { fd-range && mode==0 && len<=1GiB }` — fallocate admission, no policy judgment.
  - Contrast (same file): L8576 `76 | 85 | 90 => native_write_path_denied(...)` — truncate(76) path IS judged.
  - Contrast: L8714 `190 | 199 => native_fd_write_denied(...)` (fsetxattr/fremovexattr) and L8719-8721 utimensat NULL-path → `native_fd_write_denied` — fd-form metadata writes ARE judged per-call.
  - `native_fd_write_denied` exists at L14047 and resolves the fd's instance path exactly for this purpose.
- No other site judges syscall 77 or 285 against `filesystem_write_deny` (grep over the whole file: single hit each, both admission-only).

## 2. Break scenario
Config: `filesystem.write.deny = ["/etc/important"]` (write-deny list non-empty).
1. Workload opens `/etc/important` with `O_RDONLY` — allowed (open-time judgment only fires for write flags, L8564-8575).
2. Workload calls `ftruncate(fd, 0)` — admission passes (fd in range), no deny judgment, kernel truncates the file to zero.
3. Same with `fallocate(fd, 0, 0, n)` — extends/allocates on a denied path.
Result: content destruction/modification on a path the operator declared write-denied. The path sibling `truncate("/etc/important", 0)` is denied (L8576), and the fd peers futimens/fsetxattr/fremovexattr are denied per-call (L8714-8721, proven by the owner's own test `write-deny covers utimensat, fsetxattr and fremovexattr`, scripts/test-native-supervision.py L607). ftruncate/fallocate are the unjudged siblings — a Syscall-Family-Parity gap of the same class as #428.

## 3. Fail-Then-Pass reproduction (design; execution belongs to CI, not this sandbox)
Extend `tests/fixtures/native-fixture.c` + `scripts/test-native-supervision.py` in the style of the existing futimens block (L575-616):
- fixture: open denied path O_RDONLY → `ftruncate(fd, 0)`; print `GINUX_FIXTURE: ftruncate-denied=<errno>`; also `fallocate(fd,0,0,4096)` → `fallocate-denied=<errno>`; control: same calls on an allowed path → 0.
- BEFORE fix: `ftruncate-denied=0` (succeeds — BUG), test asserting `-1` FAILS.
- AFTER fix (add `77 | 285 => native_fd_write_denied(instance.config(), host_pid, registers.rdi)` to the path_policy_denied match, mirroring L8714): both return -EPERM, test PASSES; allowed-path controls stay 0; existing suite unchanged.
- Evidence status: location/parity MEASURED by code read on 8fdf4e45; runtime break INFERRED from the traced decision path (no local execution per policy — heavy runs in Actions only).

## 4. Suggested minimal fix (owner's call, ~2 lines)
In the `path_policy_denied` match (main.rs ~L8714), extend the fd-write arm:
`190 | 199 | 77 | 285 => native_fd_write_denied(instance.config(), host_pid, registers.rdi)`
(285 currently reaches admission with mode==0 only; the deny judgment must run before admission.)
