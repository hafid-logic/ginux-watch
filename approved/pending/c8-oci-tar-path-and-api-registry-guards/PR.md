### What
Pins two OCI intake guards: `safe_tar_path` silently drops `.` components
while still rejecting parent components, and `api_registry` maps `docker.io`
to `registry-1.docker.io` while passing every other registry through.

### Why it matters
Deleting the CurDir arm makes every dot-prefixed layer entry an extraction
error, and inverting the docker.io comparison points every Docker Hub pull
away from the API endpoint. No existing test covers either edge.

### Mutation evidence (fail-then-pass)
| Mutant | Existing suite | New test |
|---|---|---|
| delete arm `Component::CurDir` | PASS (survives) | FAIL (killed) |
| `api_registry` `==` -> `!=` | PASS (survives) | FAIL (killed) |

Baseline (clean tree + new test): PASS. Reproduce: `cargo test -p ginux-oci --lib tar_paths_allow_curdir_and_api_registry`.

Spec-Ref: OCI layer extraction path rules (CurDir dropped, ParentDir rejected); docker.io API endpoint mapping
