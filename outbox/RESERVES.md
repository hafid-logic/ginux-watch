# Reserves ready for owner to open (one click, pre-filled title+body)

Opening upstream is ALWAYS human. Each link opens GitHub's PR form pre-filled (English, GFM, AI footer). No manual copying.

## Zero-Conflict Matrix (phase 4)

**Rule (phase 11):** same-file reserves are batch-compatible when their injection hunks are ≥15 lines apart (Hunk-Disjoint). Same-crate different-file is always safe. Hold only when hunks overlap.

### Recommended Conflict-Free Batch (open these together)

- `tests/instance-derive-grants-device-read-write` (ginux-instance → `crates/ginux-instance/src/lib.rs`) — [Open](https://github.com/gmkurtzer/ginux/compare/main...hafid-logic:tests/instance-derive-grants-device-read-write?quick_pull=1&title=tests%28instance%29%3A+pin+derive_contract_grants+device+read%2Fwrite+arms+yield+device.%2A%2A+rules&body=%23%23%23+What%0APins+the+device+read+and+write+arms+of+derive_contract_grants%3A+non-empty+device_read+yields+a+device.%2A%2A+read+rule+and+non-empty+device_write+yields+a+device.%2A%2A+write+rule.%0A%0A%23%23%23+Why+it+matters%0AInverting+either+emptiness+guard+drops+the+corresponding+device+grant%2C+silently+denying+intended+device+access.%0A%0A%23%23%23+Mutation+evidence%0ATargeted+mutants+del-595c12+and+del-598c12+survive+the+existing+suite%3B+this+test+kills+both+by+asserting+contract_read+and+contract_write+each+contain+device.%2A%2A.%0A%0ASpec-Ref%3A+contract+grant+derivation+%28device+read%2Fwrite+policies+imply+device.%2A%2A+rules%29%0A%0ASpec-Ref%3A+contract+grant+derivation+%28device+read%2Fwrite+policies+imply+device.%2A%2A+rules%29%0A%0APrepared+with+AI+assistance%3B+reviewed+by+me.)

### All reserves grouped by target file

#### `crates/ginux-instance/src/lib.rs`
- `tests/instance-derive-grants-device-read-write` ✅ batch — [Open](https://github.com/gmkurtzer/ginux/compare/main...hafid-logic:tests/instance-derive-grants-device-read-write?quick_pull=1&title=tests%28instance%29%3A+pin+derive_contract_grants+device+read%2Fwrite+arms+yield+device.%2A%2A+rules&body=%23%23%23+What%0APins+the+device+read+and+write+arms+of+derive_contract_grants%3A+non-empty+device_read+yields+a+device.%2A%2A+read+rule+and+non-empty+device_write+yields+a+device.%2A%2A+write+rule.%0A%0A%23%23%23+Why+it+matters%0AInverting+either+emptiness+guard+drops+the+corresponding+device+grant%2C+silently+denying+intended+device+access.%0A%0A%23%23%23+Mutation+evidence%0ATargeted+mutants+del-595c12+and+del-598c12+survive+the+existing+suite%3B+this+test+kills+both+by+asserting+contract_read+and+contract_write+each+contain+device.%2A%2A.%0A%0ASpec-Ref%3A+contract+grant+derivation+%28device+read%2Fwrite+policies+imply+device.%2A%2A+rules%29%0A%0ASpec-Ref%3A+contract+grant+derivation+%28device+read%2Fwrite+policies+imply+device.%2A%2A+rules%29%0A%0APrepared+with+AI+assistance%3B+reviewed+by+me.)
