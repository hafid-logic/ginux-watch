### What
Pins the four kernel-view arms of `InstanceConfig::derive_contract_grants`:
non-empty `kernel.proc_read` derives the `proc.**` read grant and non-empty
`kernel.sys_read` derives the `sys.**` read grant, while empty kernel write
lists derive no kernel write grants.

### Why it matters
Inverting or dropping any of these guards silently widens or narrows the
kernel-view contract. The existing self-contained recipe test only asserts
`contract_read[0] == "filesystem.**"`, so the proc/sys grant families and the
empty-list negative case are unpinned and the guard mutations survive.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| `!kernel_proc_read...is_empty()` -> `is_empty()` | PASS (survives) | FAIL (killed: proc.** read grant missing) |
| `!kernel_sys_read...is_empty()` -> `is_empty()` | PASS (survives) | FAIL (killed: sys.** read grant missing) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-instance --lib kernel_grants_derive`.

Spec-Ref: contract grant derivation from kernel view policies (proc/sys read-write families)

Prepared with AI assistance; reviewed by me.