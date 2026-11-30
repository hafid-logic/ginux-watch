# Reserves ready for owner to open (one click, pre-filled title+body)

Opening upstream is ALWAYS human. Each link opens GitHub's PR form pre-filled (English, GFM, AI footer). No manual copying.

## Zero-Conflict Matrix (phase 4)

**Rule (phase 11):** same-file reserves are batch-compatible when their injection hunks are ≥15 lines apart (Hunk-Disjoint). Same-crate different-file is always safe. Hold only when hunks overlap.

### Recommended Conflict-Free Batch (open these together)


### All reserves grouped by target file

## fix/init-ftruncate-fallocate-write-deny @ f860a6c6 — CI GREEN 100% (run 46427928004)
Open (owner only): https://github.com/gmkurtzer/ginux/compare/main...hafid-logic:fix/init-ftruncate-fallocate-write-deny?expand=1
Title+body ready: outbox/proposals/fix-ftruncate-PR-ready.md (update head SHA to f860a6c6).
Fail-Then-Pass proven on runner: denied ftruncate/fallocate=-1 (were 0 pre-fix); allowed controls=0 via O_WRONLY fd.
