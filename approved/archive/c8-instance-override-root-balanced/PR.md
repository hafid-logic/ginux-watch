### What
Pins the instance.root override arm and the balanced execution-profile arm; unquoted values fail closed atomically.

### Why it matters
Deleting either arm silently ignores operator overrides; existing override tests cover id/vcpus/hostname but not root or the balanced profile value.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| delete `instance.root` arm | PASS (survives) | FAIL (killed) |
| delete `b"balanced"` arm | PASS (survives) | FAIL (killed) |

Baseline: PASS. Reproduce: `cargo test -p ginux-instance --lib override_root_and_balanced`.

Spec-Ref: docs/gate-9.75-instance-specification.md

Prepared with AI assistance; reviewed by me.
