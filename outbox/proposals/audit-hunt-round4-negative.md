# audit-hunt round 4 (phase 31) — OCI/VFS links + /proc siblings, budget 5 calls

Base: upstream 2c657ed9. Kind: AUDIT (G4-exempt). No confirmed bug; one INFERRED-safe delegation documented.

## OCI hardlink/symlink/whiteout (crates/ginux-oci/src/lib.rs)
- safe_tar_path (L516): rejects ParentDir/root/prefix components, strips CurDir — entry paths cannot escape.
- unpack_entries (L434) delegates to tar crate unpack_in; hardlink/symlink TARGET validation is the tar crate's own within-dst safety (MEASURED phase-33: grep over the whole file shows exactly ONE unpack call (unpack_in, L445) and ZERO link_name/EntryType handling — link-target validation is wholly delegated to the tar crate; no manual bypass path exists in our code).
- Whiteout parent walk safe_whiteout_dir (L455, post-#329) refuses every symlink component; opaque .wh..wh..opq handled; remove_path uses symlink_metadata (no follow).
- No link_target inspection in OUR code: acceptable only because tar validates; flagged as a future hardening candidate (explicit link_path check) but NOT a confirmed bug.

## VFS symlink resolution (crates/ginux-vfs/src/lib.rs resolve_components L223)
- Symlink targets re-enter the SAME resolution loop: absolute target resets to root (len=1), relative joins parent, ".." clamped at root (InvalidPath if above), 16-follow cap, NUL rejected. Escape-safe by construction; no unjudged target path.

## /proc siblings (main.rs)
- symlink(88)/symlinkat(266) write-path-judged (L8609/L8705); /proc/self/fd translation present for open/openat/linkat (L8541+) and inotify (L9210); chdir(80) in admission list (L12333). renameat2(316) both operands judged (phase-27 finding). No unjudged /proc/pid/root sibling found within budget.

Conclusion: 0 confirmed bugs. Future hardening note: explicit OCI link_path validation independent of the tar crate.
