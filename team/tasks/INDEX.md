# Task index — contribution pipeline (phase-12, auto-refreshed)

Read `docs/PIPELINE-PLAYBOOK.md` first. Cap: 5 open upstream PRs; preparation uncapped.
Invariant: open(5) + pushed-reserve(5) = 10. Zero-wait: no runner polling in sessions.

## STOCK (auto-authored, awaiting proof)
- packages: c8-instance-contract-default-arms, c8-instance-kernel-grants-derive, c8-instance-network-source-ipv4, c8-instance-override-hooks-access-arms, c8-instance-privilege-setid-allowlist, c8-process-futex-remove-task, c8-process-has-waitable-child, c8-process-views-capacity-count

## RESERVES (pushed to fork, ready for owner to open)
- branches: (empty)

## PROVEN
- proven total: 5

## READY TO BUILD (measured survivors, screened for value)
- T-live-apply_override_inner  (ginux-instance:apply_override_inner, 76 live mutants, score 242)
- T-live-parse_field  (ginux-instance:parse_field, 58 live mutants, score 189)
- T-live-finish  (ginux-instance:finish, 9 live mutants, score 42)
- T-live-derive_contract_grants  (ginux-instance:derive_contract_grants, 12 live mutants, score 41)
- T-live-exec_group  (ginux-process:exec_group, 4 live mutants, score 37)
- T-live-privilege_setid_denied  (ginux-instance:privilege_setid_denied, 7 live mutants, score 34)
- T-live-retain  (ginux-process:retain, 2 live mutants, score 32)
- T-live-network_source_ipv4  (ginux-instance:network_source_ipv4, 10 live mutants, score 31)

## REJECTED (do not retry)
- display/format mutants (init name rendering, human_size) — out of scope by policy
- allocator c_char — fixed upstream; also overlaps contributor PR #313
- blanket `RUSTFLAGS=''` in Makefile — breaks freestanding builds

