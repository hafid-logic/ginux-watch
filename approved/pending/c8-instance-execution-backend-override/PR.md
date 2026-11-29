### What
Pins the `execution.backend` command-line override arm: `ptrace-sysemu`, `ptrace-native` and `interpreter` each map to their ExecutionBackend variant through `apply_override`, and an unknown backend name is rejected fail-closed.

### Why it matters
Deleting the override arm or the ptrace variant arms turns the request into UnknownField/InvalidValue, so operators lose per-override backend selection; the existing suite never drives this arm with any backend value, so every mutation survives today.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| delete arm `b"execution.backend"` | PASS (survives) | FAIL (killed) |
| delete ptrace-sysemu + ptrace-native arms | PASS (survives) | FAIL (killed) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-instance --lib execution_backend_override_maps`.

Spec-Ref: execution backend override intake mapping (interpreter/ptrace-sysemu/ptrace-native, fail-closed)