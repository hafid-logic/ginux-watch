### What
Pins `ProcessTable::reap_thread`: a running thread is rejected, a signaled-dead non-leader thread retires and its slot empties, and a process leader is never waitable through this path even when exited.

### Why it matters
`reap_thread` is the fast retirement path for dead threads; stubbing it leaks exited threads forever, and flipping the leader/running guard to `&&` lets callers reap process leaders, corrupting wait semantics. The existing suite never calls `reap_thread`, so both mutants survive.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| stub body -> `Ok(())` | PASS (survives) | FAIL (killed: running thread reaped) |
| leader/running guard `||` -> `&&` | PASS (survives) | FAIL (killed: exited leader reaped) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-process --lib reap_thread_retires`.

Spec-Ref: thread retirement contract (exited non-leader only, slot emptied)