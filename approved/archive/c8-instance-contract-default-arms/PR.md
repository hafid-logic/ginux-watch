### What
Pins the `contract.network.default` and `contract.kernel.default` override
arms: both accept a valid default policy (validating the value through
`parse_contract_default`) and reject an invalid one, without mutating state.

### Why it matters
Deleting either arm fails the override closed with `UnknownField`, so
operators can no longer re-assert section defaults from the command line;
the adjacent `contract.filesystem.default` and `contract.syscalls.default`
arms are pinned by earlier packages but these two are not exercised anywhere.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| delete arm `contract.network.default` | PASS (survives) | FAIL (killed) |
| delete arm `contract.kernel.default` | PASS (survives) | FAIL (killed) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-instance --lib override_contract_default`.

Spec-Ref: contract section default intake validation (network/kernel fail-closed arms)

Prepared with AI assistance; reviewed by me.