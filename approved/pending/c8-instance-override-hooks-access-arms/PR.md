### What
Pins the `hooks.pre_boot` (list) and `access.uid` (u64) arms of
`InstanceConfig::apply_override_inner`: each routes to its own typed parser,
lands exactly, and re-pinning one leaves the other untouched.

### Why it matters
Deleting either arm drops the operator's override into the `_ =>` fallthrough
and fails closed with `UnknownField`, so pre-boot hooks or a run-as uid from
the command line would silently never apply. Existing override tests pin
id/workdir/environment/backend/interface/port_forwards but never these arms.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| delete arm `hooks.pre_boot` | PASS (survives) | FAIL (killed: override rejected) |
| delete arm `access.uid` | PASS (survives) | FAIL (killed: override rejected) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-instance --lib override_hooks_and_access`.

Spec-Ref: InstanceConfig command-line override contract (pre-boot hook list / access uid intake)

Prepared with AI assistance; reviewed by me.