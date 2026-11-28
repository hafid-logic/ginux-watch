# Task index — contribution pipeline (phase-12, auto-refreshed)

Read `docs/PIPELINE-PLAYBOOK.md` first. Cap: 5 open upstream PRs; preparation uncapped.
Invariant: open(5) + pushed-reserve(5) = 10. Zero-wait: no runner polling in sessions.

## STOCK (auto-authored, awaiting proof)
- packages: c8-instance-contract-default-arms, c8-instance-kernel-grants-derive, c8-instance-network-source-ipv4, c8-instance-override-hooks-access-arms, c8-instance-privilege-setid-allowlist, c8-process-futex-remove-task, c8-process-has-waitable-child, c8-process-views-capacity-count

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
- T-live-views  (ginux-process:views, 5 live mutants, score 30)
- T-live-reap_thread  (ginux-process:reap_thread, 2 live mutants, score 29)

## REJECTED (do not retry)
- display/format mutants (init name rendering, human_size) — out of scope by policy
- allocator c_char — fixed upstream; also overlaps contributor PR #313
- blanket `RUSTFLAGS=''` in Makefile — breaks freestanding builds

