# Task index — contribution pipeline (phase-12, auto-refreshed)

Read `docs/PIPELINE-PLAYBOOK.md` first. Cap: 5 open upstream PRs; preparation uncapped.
Invariant: open(5) + pushed-reserve(5) = 10. Zero-wait: no runner polling in sessions.

## STOCK (auto-authored, awaiting proof)
- packages: c8-fs-policy-descriptor-rights-create-metadata-classes, c8-kernel-views-cgroup-read-arms-and-path-limit, c8-vfs-resolve-components-dot-and-anchor-guards, c8-vfs-write-file-size-boundary

## RESERVES (pushed to fork, ready for owner to open)
- branches: tests/instance-contract-default-arms, tests/process-futex-remove-task, tests/process-views-capacity-count

## PROVEN
- proven total: 8

## READY TO BUILD (measured survivors, screened for value)
- T-live-apply_override_inner  (ginux-instance:apply_override_inner, 56 live mutants, score 183)
- T-live-parse_field  (ginux-instance:parse_field, 54 live mutants, score 177)
- T-live-derive_contract_grants  (ginux-instance:derive_contract_grants, 10 live mutants, score 36)
- T-live-retain  (ginux-process:retain, 2 live mutants, score 32)
- T-live-remove_task  (ginux-process:remove_task, 3 live mutants, score 31)
- T-live-finish  (ginux-instance:finish, 5 live mutants, score 30)
- T-live-reap_thread  (ginux-process:reap_thread, 2 live mutants, score 29)
- T-live-set_cloexec  (ginux-process:set_cloexec, 2 live mutants, score 29)

## REJECTED (do not retry)
- display/format mutants (init name rendering, human_size) — out of scope by policy
- allocator c_char — fixed upstream; also overlaps contributor PR #313
- blanket `RUSTFLAGS=''` in Makefile — breaks freestanding builds

