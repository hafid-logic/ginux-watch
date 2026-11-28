# Withdrawn nomination (phase-14 owner review)

`oci-tar-path-and-api-registry-guards` bundles TWO independent behaviors to
reach the 2-mutation threshold: (a) tar path CurDir tolerance and
(b) docker.io API-registry mapping — one mutant each (`del-curdir-arm`,
`neq-api-registry`). Per phase-14 directive this form is not nominable.

Re-entry condition: re-author as a SINGLE contract with >= 2 mutants inside
one behavior (e.g., two observable guards of the tar path normalization), or
as two separate packages each clearing the threshold on its own.
