# Reserves ready for owner to open (one click, pre-filled title+body)

Opening upstream is ALWAYS human. Each link opens GitHub's PR form pre-filled (English, GFM, AI footer). No manual copying.

## Zero-Conflict Matrix (phase 4)

**Rule (phase 11):** same-file reserves are batch-compatible when their injection hunks are ≥15 lines apart (Hunk-Disjoint). Same-crate different-file is always safe. Hold only when hunks overlap.

### Recommended Conflict-Free Batch (open these together)

- `tests/process-setpgid-session-isolation` (ginux-process → `crates/ginux-process/src/lib.rs`) — [Open](https://github.com/gmkurtzer/ginux/compare/main...hafid-logic:tests/process-setpgid-session-isolation?quick_pull=1&title=tests%28process%29%3A+pin+setpgid+group-exists+session+isolation+and+occupancy&body=%23%23%23+What%0Asetpgid+may+join+only+a+group+held+by+an+occupied+task+in+the+SAME+session%3B+cross-session+and+unoccupied+group+ids+are+denied%3B+own-pid+control+stays+valid.%0A%0A%23%23%23+Why+it+matters%0AExisting+job-control+tests+pin+the+happy+path+and+parent+permission%3B+the+group-exists+membership+predicate+%28occupancy+%2B+session+equality%29+is+unpinned%2C+so+loosening+either+conjunct+survives.+Fresh+scan+on+8fdf4e45+proves+both+arms+survive+%28SEMANTIC_R3+warning+overridden+per+architect+decision%29.%0A%0A%23%23%23+Mutation+evidence+%28fail-then-pass%29%0A%7C+Mutant+%7C+Existing+suite+%7C+New+test+%7C%0A%7C---%7C---%7C---%7C%0A%7C+%60occupied+%26%26%60+-%3E+%60occupied+%7C%7C%60+%7C+PASS+%28survives%29+%7C+FAIL+%28killed%29+%7C%0A%7C+%60session+%3D%3D%60+-%3E+%60session+%21%3D%60+%7C+PASS+%28survives%29+%7C+FAIL+%28killed%29+%7C%0A%0ABaseline%3A+PASS.+Reproduce%3A+%60cargo+test+-p+ginux-process+--lib+setpgid_group_exists%60.%0A%0APrepared+with+AI+assistance%3B+reviewed+by+me.%0A)

### All reserves grouped by target file

#### `crates/ginux-process/src/lib.rs`
- `tests/process-setpgid-session-isolation` ✅ batch — [Open](https://github.com/gmkurtzer/ginux/compare/main...hafid-logic:tests/process-setpgid-session-isolation?quick_pull=1&title=tests%28process%29%3A+pin+setpgid+group-exists+session+isolation+and+occupancy&body=%23%23%23+What%0Asetpgid+may+join+only+a+group+held+by+an+occupied+task+in+the+SAME+session%3B+cross-session+and+unoccupied+group+ids+are+denied%3B+own-pid+control+stays+valid.%0A%0A%23%23%23+Why+it+matters%0AExisting+job-control+tests+pin+the+happy+path+and+parent+permission%3B+the+group-exists+membership+predicate+%28occupancy+%2B+session+equality%29+is+unpinned%2C+so+loosening+either+conjunct+survives.+Fresh+scan+on+8fdf4e45+proves+both+arms+survive+%28SEMANTIC_R3+warning+overridden+per+architect+decision%29.%0A%0A%23%23%23+Mutation+evidence+%28fail-then-pass%29%0A%7C+Mutant+%7C+Existing+suite+%7C+New+test+%7C%0A%7C---%7C---%7C---%7C%0A%7C+%60occupied+%26%26%60+-%3E+%60occupied+%7C%7C%60+%7C+PASS+%28survives%29+%7C+FAIL+%28killed%29+%7C%0A%7C+%60session+%3D%3D%60+-%3E+%60session+%21%3D%60+%7C+PASS+%28survives%29+%7C+FAIL+%28killed%29+%7C%0A%0ABaseline%3A+PASS.+Reproduce%3A+%60cargo+test+-p+ginux-process+--lib+setpgid_group_exists%60.%0A%0APrepared+with+AI+assistance%3B+reviewed+by+me.%0A)

## fix/init-ftruncate-fallocate-write-deny @ 6eb6a050 — CI GREEN 3/3 (run 46427928004)
**Title (paste):** fix(init): judge ftruncate and fallocate against the write-deny list
**Open (owner only, R1):** https://github.com/gmkurtzer/ginux/compare/main...hafid-logic:fix/init-ftruncate-fallocate-write-deny?expand=1
**Full body:** outbox/proposals/fix-ftruncate-PR-ready.md (verified title+body, head 6eb6a050, 2-commit prefill note).
Fail-Then-Pass on runner: denied ftruncate/fallocate=-1 (0 pre-fix); allowed controls=0 (O_WRONLY fd).

### Single-commit pre-fill verified (phase 29 follow-up, owner directive)
Branch squashed to ONE commit 6eb6a050 (tree byte-identical to green f860a6c6, diff=0);
message = exact PR title + full body; Spec-Ref x1, R2 closing line x1; ahead_by=1 behind_by=0.
GitHub native compare link now pre-fills title AND body automatically.
Rewrite authorized by owner instruction this turn ("تأكد من وجود النص والعنوان الصحيح ... ثم ادفع");
force-with-lease pinned to the old head; branch never opened upstream.
