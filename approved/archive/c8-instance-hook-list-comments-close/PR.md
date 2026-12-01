### What
Multiline pre_boot lists skip blank and comment lines and require the closing bracket; a missing bracket fails.

### Why it matters
The existing multiline test uses triple-quoted scripts, not comment lines or a bare list; loosening the comment predicate or inverting the close check survives it.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| `is_empty() ||` -> `is_empty() &&` | PASS (survives) | FAIL (killed) |
| `line == b"]"` -> `line != b"]"` | PASS (survives) | FAIL (killed) |

Baseline: PASS. Reproduce: `cargo test -p ginux-instance --lib multiline_hook_list_skips`.

Spec-Ref: docs/gate-9.75-instance-specification.md

Prepared with AI assistance; reviewed by me.
