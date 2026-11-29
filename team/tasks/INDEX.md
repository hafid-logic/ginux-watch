# Task index — contribution pipeline (phase-12, auto-refreshed)

Read `docs/PIPELINE-PLAYBOOK.md` first. Cap: 5 open upstream PRs; preparation uncapped.
Invariant: open(5) + pushed-reserve(5) = 10. Zero-wait: no runner polling in sessions.

## STOCK (auto-authored, awaiting proof)
- packages: c8-instance-derive-grants-device-read, c8-vfs-resolve-components-dot-and-anchor-guards

## RESERVES (pushed to fork, ready for owner to open)
- branches: (empty)

## PROVEN
- proven total: 0

## READY TO BUILD (measured survivors, screened for value)
- T-live-apply_override_inner  (ginux-instance:apply_override_inner, 56 live mutants, score 183)
- T-live-derive_contract_grants  (ginux-instance:derive_contract_grants, 10 live mutants, score 36)
- T-live-retain  (ginux-process:retain, 2 live mutants, score 32)
- T-live-resolve_components  (ginux-vfs:resolve_components, 4 live mutants, score 24)
- T-live-validate_policy_path  (ginux-instance:validate_policy_path, 2 live mutants, score 22)
- T-live-parse_multiline_hook_list  (ginux-instance:parse_multiline_hook_list, 2 live mutants, score 21)
- T-live-validate_volume  (ginux-instance:validate_volume, 2 live mutants, score 21)
- T-live-registry_token  (ginux-oci:registry_token, 7 live mutants, score 20)

## REJECTED (do not retry)
- display/format mutants (init name rendering, human_size) — out of scope by policy
- allocator c_char — fixed upstream; also overlaps contributor PR #313
- blanket `RUSTFLAGS=''` in Makefile — breaks freestanding builds

