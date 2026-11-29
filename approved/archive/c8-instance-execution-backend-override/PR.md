### What
Pins the `execution.backend` override intake mapping: `interpreter` is accepted under the security profile, ptrace pairings are refused with `UnsupportedExecution`, and unknown backend names are refused fail-closed with `InvalidValue`.

### Why it matters
`apply_override` walks the same validation rules as file configuration; deleting the backend arm or the ptrace arm lines silently changes which backend values reach the instance config. The existing suite drives the file-parse path (`accepts_native_ptrace_execution_pair`) but never the override path, so both mutations survive today.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| rename `b"interpreter"` arm literal (override path) | PASS (survives) | FAIL (killed) |
| delete ptrace arm lines (override path) | PASS (survives) | FAIL (killed) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-instance --lib execution_backend_override_intake`.

Spec-Ref: execution.backend override intake mapping + fail-closed pairing gate