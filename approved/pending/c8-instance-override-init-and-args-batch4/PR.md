### What
Pins the `instance.init` (typed string) and `instance.args` (typed list)
override arms of `InstanceConfig::apply_override_inner`: each key routes to
its own typed parser and lands in the config, a re-pin of one key replaces
exactly that key's value without touching the other, and an unknown key
still fails closed with `UnknownField`.

### Why it matters
These arms are the command-line override intake for the container init and
argv. Deleting either arm silently drops the operator's override (or, after
the fallthrough, fails the whole override with UnknownField), so an init
path or argv from the command line would never reach the instance. Existing
tests pin vcpus/hostname/network overrides but never these two arms.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| delete arm `b"instance.init"` | PASS (survives) | FAIL (killed: override rejected) |
| delete arm `b"instance.args"` | PASS (survives) | FAIL (killed: override rejected) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-instance --lib apply_override_sets_init_and_args`.

Spec-Ref: InstanceConfig command-line override contract (typed init path / argv list intake)

Prepared with AI assistance; reviewed by me.