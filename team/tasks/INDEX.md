# Task index — contribution pipeline (phase-12, auto-refreshed)

Read `docs/PIPELINE-PLAYBOOK.md` first. Cap: 5 open upstream PRs; preparation uncapped.
Invariant: open(5) + pushed-reserve(5) = 10. Zero-wait: no runner polling in sessions.

## STOCK (auto-authored, awaiting proof)
- packages: c8-instance-override-profile-arms, c8-instance-recipe-completeness-gate, c8-process-setpgid-session-isolation

## RESERVES (pushed to fork, ready for owner to open)
- branches: (empty)

## PROVEN
- proven total: 0

## READY TO BUILD (measured survivors, screened for value)
- T-live-parse_field  (ginux-instance:parse_field, 54 live mutants, score 177)
- T-live-apply_override_inner  (ginux-instance:apply_override_inner, 46 live mutants, score 153)
- T-live-validate  (ginux-instance:validate, 23 live mutants, score 92)
- T-live-open  (ginux-vfs:open, 9 live mutants, score 46)
- T-live-release  (ginux-process:release, 5 live mutants, score 42)
- T-live-set_process_group_for  (ginux-process:set_process_group_for, 5 live mutants, score 40)
- T-live-set_signal_action  (ginux-process:set_signal_action, 3 live mutants, score 36)
- T-live-signal_action  (ginux-process:signal_action, 3 live mutants, score 36)

## REJECTED (do not retry)
- display/format mutants (init name rendering, human_size) — out of scope by policy
- allocator c_char — fixed upstream; also overlaps contributor PR #313
- blanket `RUSTFLAGS=''` in Makefile — breaks freestanding builds

