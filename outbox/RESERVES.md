# Reserves ready for owner to open (one click, pre-filled title+body)

Opening upstream is ALWAYS human. Each link opens GitHub's PR form pre-filled (English, GFM, AI footer). No manual copying.

## Zero-Conflict Matrix (phase 4)

**Rule (phase 11):** same-file reserves are batch-compatible when their injection hunks are ≥15 lines apart (Hunk-Disjoint). Same-crate different-file is always safe. Hold only when hunks overlap.

### Recommended Conflict-Free Batch (open these together)

- `tests/process-eventfd-semaphore-decrement` (ginux-process → `crates/ginux-process/src/lib.rs`) — [Open](https://github.com/gmkurtzer/ginux/compare/main...hafid-logic:tests/process-eventfd-semaphore-decrement?quick_pull=1&title=tests%28process%29%3A+pin+EventFd+semaphore+read+decrements+exactly+one&body=%23%23%23+What%0APins+EventFd+semaphore+read%3A+each+read+consumes+exactly+one+count+and+the+fourth+read+on+a+3-count+descriptor+blocks.%0A%0A%23%23%23+Why+it+matters%0AThe+decrement+is+the+semaphore+contract%3B+incrementing+or+dividing+leaves+the+counter+nonzero+and+silently+admits+extra+reads.+Existing+tests+use+non-semaphore+mode+only.%0A%0A%23%23%23+Mutation+evidence+%28fail-then-pass%29%0A%7C+Mutant+%7C+Existing+suite+%7C+New+test+%7C%0A%7C---%7C---%7C---%7C%0A%7C+%60counter+-%3D+1%60+-%3E+%60%2B%3D+1%60+%7C+PASS+%28survives%29+%7C+FAIL+%28killed%29+%7C%0A%7C+%60counter+-%3D+1%60+-%3E+%60%2F%3D+1%60+%7C+PASS+%28survives%29+%7C+FAIL+%28killed%29+%7C%0A%0ABaseline%3A+PASS.+Reproduce%3A+%60cargo+test+-p+ginux-process+--lib+eventfd_semaphore_read%60.%0A%0ASpec-Ref%3A+docs%2Fabi-contract-coverage.md%0A%0APrepared+with+AI+assistance%3B+reviewed+by+me.%0A)

### All reserves grouped by target file

#### `crates/ginux-process/src/lib.rs`
- `tests/process-eventfd-semaphore-decrement` ✅ batch — [Open](https://github.com/gmkurtzer/ginux/compare/main...hafid-logic:tests/process-eventfd-semaphore-decrement?quick_pull=1&title=tests%28process%29%3A+pin+EventFd+semaphore+read+decrements+exactly+one&body=%23%23%23+What%0APins+EventFd+semaphore+read%3A+each+read+consumes+exactly+one+count+and+the+fourth+read+on+a+3-count+descriptor+blocks.%0A%0A%23%23%23+Why+it+matters%0AThe+decrement+is+the+semaphore+contract%3B+incrementing+or+dividing+leaves+the+counter+nonzero+and+silently+admits+extra+reads.+Existing+tests+use+non-semaphore+mode+only.%0A%0A%23%23%23+Mutation+evidence+%28fail-then-pass%29%0A%7C+Mutant+%7C+Existing+suite+%7C+New+test+%7C%0A%7C---%7C---%7C---%7C%0A%7C+%60counter+-%3D+1%60+-%3E+%60%2B%3D+1%60+%7C+PASS+%28survives%29+%7C+FAIL+%28killed%29+%7C%0A%7C+%60counter+-%3D+1%60+-%3E+%60%2F%3D+1%60+%7C+PASS+%28survives%29+%7C+FAIL+%28killed%29+%7C%0A%0ABaseline%3A+PASS.+Reproduce%3A+%60cargo+test+-p+ginux-process+--lib+eventfd_semaphore_read%60.%0A%0ASpec-Ref%3A+docs%2Fabi-contract-coverage.md%0A%0APrepared+with+AI+assistance%3B+reviewed+by+me.%0A)
