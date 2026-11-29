# Reserves ready for owner to open (one click, pre-filled title+body)

Opening upstream is ALWAYS human. Each link opens GitHub's PR form pre-filled (English, GFM, AI footer). No manual copying.

## Zero-Conflict Matrix (phase 4)

**Rule (phase 11):** same-file reserves are batch-compatible when their injection hunks are ≥15 lines apart (Hunk-Disjoint). Same-crate different-file is always safe. Hold only when hunks overlap.

### Recommended Conflict-Free Batch (open these together)

- `tests/process-retain-live-and-range-guard` (ginux-process → `crates/ginux-process/src/lib.rs`) — [Open](https://github.com/gmkurtzer/ginux/compare/main...hafid-logic:tests/process-retain-live-and-range-guard?quick_pull=1&title=tests%28process%29%3A+pin+retain+live-pipe+increment+and+out-of-range+guard&body=%23%23%23+What%0APins+PipeSpace%3A%3Aretain%3A+a+live+in-range+pipe+has+its+end+count+incremented%2C+while+an+out-of-range+pipe+id+is+a+safe+no-op.%0A%0A%23%23%23+Why+it+matters%0AWeakening+the+range+guard+%28%3C+to+%3C%3D%29+or+the+conjunction+%28%26%26+to+%7C%7C%29+indexes+past+the+pipe+array+on+an+out-of-range+id%2C+panicking+the+mirror+loop.%0A%0A%23%23%23+Mutation+evidence%0ATargeted+mutants+op2val-1315c18+and+op2val-1315c26+survive+the+existing+suite%3B+this+test+kills+both+by+retaining+an+out-of-range+id+and+asserting+no+panic+and+no+count+change.%0A%0ASpec-Ref%3A+pipe+end+retention+contract+%28live+in-range+increment%2C+out-of-range+safe+no-op%29%0A%0ASpec-Ref%3A+pipe+end+retention+contract+%28live+in-range+increment%2C+out-of-range+safe+no-op%29%0A%0APrepared+with+AI+assistance%3B+reviewed+by+me.)

### All reserves grouped by target file

#### `crates/ginux-process/src/lib.rs`
- `tests/process-retain-live-and-range-guard` ✅ batch — [Open](https://github.com/gmkurtzer/ginux/compare/main...hafid-logic:tests/process-retain-live-and-range-guard?quick_pull=1&title=tests%28process%29%3A+pin+retain+live-pipe+increment+and+out-of-range+guard&body=%23%23%23+What%0APins+PipeSpace%3A%3Aretain%3A+a+live+in-range+pipe+has+its+end+count+incremented%2C+while+an+out-of-range+pipe+id+is+a+safe+no-op.%0A%0A%23%23%23+Why+it+matters%0AWeakening+the+range+guard+%28%3C+to+%3C%3D%29+or+the+conjunction+%28%26%26+to+%7C%7C%29+indexes+past+the+pipe+array+on+an+out-of-range+id%2C+panicking+the+mirror+loop.%0A%0A%23%23%23+Mutation+evidence%0ATargeted+mutants+op2val-1315c18+and+op2val-1315c26+survive+the+existing+suite%3B+this+test+kills+both+by+retaining+an+out-of-range+id+and+asserting+no+panic+and+no+count+change.%0A%0ASpec-Ref%3A+pipe+end+retention+contract+%28live+in-range+increment%2C+out-of-range+safe+no-op%29%0A%0ASpec-Ref%3A+pipe+end+retention+contract+%28live+in-range+increment%2C+out-of-range+safe+no-op%29%0A%0APrepared+with+AI+assistance%3B+reviewed+by+me.)
