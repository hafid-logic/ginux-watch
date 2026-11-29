# vfs-resolve withdrawn (phase 15, runner gate)

Runner evidence (46250741971): all 3 mutants `survives=false` — the EXISTING vfs suite already
kills del-dot-skip / gt-ge-root-anchor / del-nul-guard, so the new test adds no marginal
coverage under the fail-then-pass gate. Package parked in followups; re-author only if a
behavior with a real gap (survives=true) is discovered in resolve_components.

Lease released as `withdrawn` 2026-11-29.