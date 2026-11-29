### What
Pins the device read and write arms of derive_contract_grants: non-empty device_read yields a device.** read rule and non-empty device_write yields a device.** write rule.

### Why it matters
Inverting either emptiness guard drops the corresponding device grant, silently denying intended device access.

### Mutation evidence
Targeted mutants del-595c12 and del-598c12 survive the existing suite; this test kills both by asserting contract_read and contract_write each contain device.**.

Spec-Ref: contract grant derivation (device read/write policies imply device.** rules)

Spec-Ref: contract grant derivation (device read/write policies imply device.** rules)

Prepared with AI assistance; reviewed by me.