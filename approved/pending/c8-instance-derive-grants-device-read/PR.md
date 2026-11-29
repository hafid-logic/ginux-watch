### What
Pins the device-read arm of derive_contract_grants: a non-empty device_read policy must yield a device.** contract read rule.

### Why it matters
Inverting the device_read emptiness guard drops the device read grant when a read policy exists, silently denying intended device access.

### Mutation evidence
Targeted mutant del-595c12 (guard inversion) survives the existing suite; this test kills it by asserting contract_read contains device.** when device_read is set.

Spec-Ref: contract grant derivation (device-read policy implies device.** read rule)

Spec-Ref: contract grant derivation (device-read policy implies device.** read rule)

Prepared with AI assistance; reviewed by me.