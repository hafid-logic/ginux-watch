### What
Pins the comment/blank-line skip in parse_multiline_hook_list: a '#' comment line and an empty line inside a hook list are skipped, leaving only the real entries.

### Why it matters
Turning the OR skip into an AND never skips comments or blanks, so they are parsed as entries, corrupting the hook list.

### Mutation evidence
Targeted mutant op2val-1939c33 survives the existing suite; this test kills it by asserting a list with a comment and a blank line yields exactly one real hook.

Spec-Ref: multiline hook list parsing (comment and blank lines skipped, real entries retained)

Prepared with AI assistance; reviewed by me.
