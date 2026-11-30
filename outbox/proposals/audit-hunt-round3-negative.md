# audit-hunt round 3 (phase 30) — negative results, budget 4 calls

Base: upstream 2c657ed9 (post #432/#433 merges). Kind: AUDIT (G4-exempt).

## utime(132)/utimes(235)/futimesat(261) vs utimensat(280)
All owned by ginux-fs-policy lane (filesystem_lane_owns includes 132/261;
inventory rows class "resolved object:metadata", route "legacy native path
route"). Path forms are judged by the lane executor; main.rs only special-cases
the fd-form (280 NULL/AT_EMPTY_PATH) because the lane already covers paths.
No unjudged sibling.

## lsetxattr(189)/lremovexattr(198) vs setxattr(188)/removexattr(197) and f-forms
188/189/197/198 all lane-owned with the same metadata class; 190/199 fd-forms
judged per-call in main.rs (and now 77/285 after #432). Consistent.

## chmod(90)/fchmod(91)/fchmodat(268)/fchmodat2(452) under write-deny
90/268/452 path-judged (setid + write paths); 91 fd-setid judged via
native_setid_fd_denied. No gap.

Conclusion: 0 new confirmed parity bugs. The #432 class (fd-form data mutation
without FMODE_WRITE requirement at the policy layer) is closed for 77/285;
remaining fd-metadata forms were already covered.
