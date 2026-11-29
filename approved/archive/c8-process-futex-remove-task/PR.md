### What
Pins `FutexTable::remove_task`: clearing a task's futex waiters on exec/exit
removes exactly that task's wait entries — other tasks' waiters on other
addresses stay armed and wakeable, and after both tasks are removed nothing
wakes.

### Why it matters
`remove_task` runs on every task teardown: a stubbed body leaks armed waiters
(zombies wake on stale addresses), `==` -> `!=` clears every OTHER task's
waiter (lost wakeups for the whole system), and `&&` -> `||` wipes active
slots indiscriminately. The existing futex test never calls `remove_task`,
so all three mutations survive.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| clear branch -> `if false` | PASS (survives) | FAIL (killed: stale waiter wakes) |
| `waiter.task == task` -> `!=` | PASS (survives) | FAIL (killed: t1 cleared instead) |
| `&&` -> `||` in clear guard | PASS (survives) | FAIL (killed: both waiters wiped) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-process --lib futex_remove_task_clears`.

Spec-Ref: futex waiter lifetime contract (per-task cleanup on teardown)

Prepared with AI assistance; reviewed by me.