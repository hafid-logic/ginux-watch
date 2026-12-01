# Reserves ready for owner to open (one click, pre-filled title+body)

Opening upstream is ALWAYS human. Each link opens GitHub's PR form pre-filled (English, GFM, AI footer). No manual copying.

## Zero-Conflict Matrix (phase 4)

**Rule (phase 11):** same-file reserves are batch-compatible when their injection hunks are ≥15 lines apart (Hunk-Disjoint). Same-crate different-file is always safe. Hold only when hunks overlap.

### Recommended Conflict-Free Batch (open these together)

- `tests/instance-override-root-balanced` (ginux-instance → `crates/ginux-instance/src/lib.rs`) — [Open](https://github.com/gmkurtzer/ginux/compare/main...hafid-logic:tests/instance-override-root-balanced?quick_pull=1&title=tests%28instance%29%3A+pin+instance.root+and+balanced-profile+override+arms&body=%23%23%23+What%0APins+the+instance.root+override+arm+and+the+balanced+execution-profile+arm%3B+unquoted+values+fail+closed+atomically.%0A%0A%23%23%23+Why+it+matters%0ADeleting+either+arm+silently+ignores+operator+overrides%3B+existing+override+tests+cover+id%2Fvcpus%2Fhostname+but+not+root+or+the+balanced+profile+value.%0A%0A%23%23%23+Mutation+evidence+%28fail-then-pass%29%0A%7C+Mutant+%7C+Existing+suite+%7C+New+test+%7C%0A%7C---%7C---%7C---%7C%0A%7C+delete+%60instance.root%60+arm+%7C+PASS+%28survives%29+%7C+FAIL+%28killed%29+%7C%0A%7C+delete+%60b%22balanced%22%60+arm+%7C+PASS+%28survives%29+%7C+FAIL+%28killed%29+%7C%0A%0ABaseline%3A+PASS.+Reproduce%3A+%60cargo+test+-p+ginux-instance+--lib+override_root_and_balanced%60.%0A%0ASpec-Ref%3A+docs%2Fgate-9.75-instance-specification.md%0A%0APrepared+with+AI+assistance%3B+reviewed+by+me.%0A)

### All reserves grouped by target file

#### `crates/ginux-instance/src/lib.rs`
- `tests/instance-override-root-balanced` ✅ batch — [Open](https://github.com/gmkurtzer/ginux/compare/main...hafid-logic:tests/instance-override-root-balanced?quick_pull=1&title=tests%28instance%29%3A+pin+instance.root+and+balanced-profile+override+arms&body=%23%23%23+What%0APins+the+instance.root+override+arm+and+the+balanced+execution-profile+arm%3B+unquoted+values+fail+closed+atomically.%0A%0A%23%23%23+Why+it+matters%0ADeleting+either+arm+silently+ignores+operator+overrides%3B+existing+override+tests+cover+id%2Fvcpus%2Fhostname+but+not+root+or+the+balanced+profile+value.%0A%0A%23%23%23+Mutation+evidence+%28fail-then-pass%29%0A%7C+Mutant+%7C+Existing+suite+%7C+New+test+%7C%0A%7C---%7C---%7C---%7C%0A%7C+delete+%60instance.root%60+arm+%7C+PASS+%28survives%29+%7C+FAIL+%28killed%29+%7C%0A%7C+delete+%60b%22balanced%22%60+arm+%7C+PASS+%28survives%29+%7C+FAIL+%28killed%29+%7C%0A%0ABaseline%3A+PASS.+Reproduce%3A+%60cargo+test+-p+ginux-instance+--lib+override_root_and_balanced%60.%0A%0ASpec-Ref%3A+docs%2Fgate-9.75-instance-specification.md%0A%0APrepared+with+AI+assistance%3B+reviewed+by+me.%0A)
