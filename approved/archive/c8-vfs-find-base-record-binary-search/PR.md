### What
Pins two genuine coverage gaps surfaced by mutation scanning on main:
(1) a read-only `VirtualFs::open` (the only public path into
`find_base_record`) must serve each base file's own bytes from the found
slot (`/base` -> `BASE`, `/usr/bin/tool` -> `TOOL`); (2) `encode_record`
accepts paths and links at their exact `MAX_PATH`/`MAX_LINK` limits and
round-trips them through `decode_record`, while one byte beyond the path
limit is rejected.

### Why it matters
Folding `find_base_record` to a constant record still opens every file but
silently serves the wrong bytes; existing tests only assert `is_ok()` on
opens, never the served content. Relaxing either `encode_record` length
guard from `>` to `>=` makes exactly-maximal records (a 256-byte path or a
128-byte link target) fail to encode, breaking long-path images. Existing
tests never exercise the exact-max boundary.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| `find_base_record` body -> `Some(1)` | PASS (survives) | FAIL (killed: `/usr/bin/tool` serves `BASE`) |
| `entry.path.len() > MAX_PATH` -> `>=` | PASS (survives) | FAIL (killed: exact-256-byte path rejected) |
| `entry.link.len() > MAX_LINK` -> `>=` | PASS (survives) | FAIL (killed: exact-128-byte link rejected) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-vfs --lib base_lookup_serves_content`.

Spec-Ref: VFS index encode limits (MAX_PATH/MAX_LINK) and base-image record lookup contract

Prepared with AI assistance; reviewed by me.