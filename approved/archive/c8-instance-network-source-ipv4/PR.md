### What
Pins `InstanceConfig::network_source_ipv4`: unset source yields `None`, a
dotted quad yields its exact four octets (including 255 and 0 octets), and
malformed shapes (octet > 255, too few/many parts, non-digits) yield `None`.

### Why it matters
The parser feeds firewall/source-address decisions: constant-folding the
result (`Some([0;4])`) fabricates a source address, `*` -> `+` corrupts every
multi-digit octet, and relaxing `value > 255` to `>=` rejects every valid
zero octet. No existing test calls `network_source_ipv4` directly, so all
these mutations survive today.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| body -> `Some([0; 4])` | PASS (survives) | FAIL (killed: None expected when unset) |
| body -> `Some([1; 4])` | PASS (survives) | FAIL (killed) |
| `value * 10` -> `value + 10` | PASS (survives) | FAIL (killed: exact octets 10.0.0.2) |
| `value > 255` -> `>=` | PASS (survives) | FAIL (killed: zero octet rejected) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-instance --lib network_source_ipv4_parses`.

Spec-Ref: network source address parsing contract (dotted-quad IPv4 bounds)

Prepared with AI assistance; reviewed by me.