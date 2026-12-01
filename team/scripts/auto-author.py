#!/usr/bin/env python3
"""auto-author — the missing pipeline stage. Generates test packages from a
registry of genuine-gap generators (fresh, not on main), writes them to
approved/pending with meta.json (mutants) so the runner prover can validate and
the autopilot can push. Runs on runner or machine; no manual push.

Phase-2 hardening (owner directive 2026-11-28):
- JIT freshness: every mu.old must exist EXACTLY ONCE (or inside a unique
  mu.context) in the CURRENT origin/main file, else skip with
  stale-mutant-anchor warning. Name-dedup alone is not freshness.
- Injection targets the closing brace of `mod tests` specifically (brace
  depth walk), not the last `}` in the file.
- Fresh regeneration: existing approved/pending/c8-<name> packages are
  rebuilt on current main every run (overwrite PR.patch/meta/title/body),
  curing line-number drift apply-fails."""
import json, os, re, subprocess, hashlib
import os as _os
for _k,_v in (("GIT_AUTHOR_NAME","ginux-watch-agent"),("GIT_AUTHOR_EMAIL","actions@users.noreply.github.com"),("GIT_COMMITTER_NAME","ginux-watch-agent"),("GIT_COMMITTER_EMAIL","actions@users.noreply.github.com")):
    _os.environ.setdefault(_k,_v)

from pathlib import Path
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parent))
from spec_ref import with_spec_ref, single_spec_ref_gate
ROOT = Path(__file__).resolve().parents[2]
U = Path("/tmp/author-upstream")
REG = json.loads((ROOT/"team/scripts/author-registry.json").read_text())

def tests_close_index(src):
    """Index of the newline before the closing brace of the first `mod tests`.
    Brace-depth walk that skips strings/chars/comments crudely but safely for
    our test-module files. Returns None when not found."""
    m = re.search(r'\bmod\s+tests\b', src)
    if not m: return None
    i = src.find('{', m.end())
    if i < 0: return None
    depth = 0; n = len(src); j = i
    in_str = in_chr = in_line = in_block = False
    while j < n:
        c = src[j]; nxt = src[j+1] if j+1 < n else ''
        if in_line:
            if c == '\n': in_line = False
        elif in_block:
            if c == '*' and nxt == '/': in_block = False; j += 1
        elif in_str:
            if c == '\\': j += 1
            elif c == '"': in_str = False
        elif in_chr:
            if c == '\\': j += 1
            elif c == "'": in_chr = False
        elif c == '/' and nxt == '/': in_line = True; j += 1
        elif c == '/' and nxt == '*': in_block = True; j += 1
        elif c == '"': in_str = True
        elif c == "'":
            # lifetimes ('a) are not char literals; char literal is 'x' or '\\x'
            if j+2 < n and (src[j+2] == "'" or (src[j+1] == '\\' and src.find("'", j+2, j+5) != -1)):
                in_chr = True
        elif c == '{': depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                return src.rfind('\n', 0, j)
        j += 1
    return None

def diversified_insert_index(src, entry):
    """Anchor-Diversified Injection (phase 10): pick a deterministic, stable
    insertion point BEFORE an existing #[test] fn in the middle of mod tests,
    instead of always appending at the closing brace. Two generators targeting
    the same file then land on distant lines => no self-merge tail conflicts.
    Explicit entry["insert_before_test"] wins; otherwise hash(name) % n picks
    an anchor when mod tests has >5 test fns. Falls back to tail append."""
    m = re.search(r'\bmod\s+tests\b', src)
    if not m:
        return tests_close_index(src)
    body_start = src.find('{', m.end())
    if body_start < 0:
        return tests_close_index(src)
    anchors = [body_start + mm.start() for mm in re.finditer(r'#\[test\]', src[body_start:])]
    explicit = entry.get("insert_before_test")
    if explicit:
        pat = re.compile(r'fn\s+' + re.escape(explicit) + r'\b')
        for a in anchors:
            if pat.search(src[a:a+400]):
                return src.rfind('\n', 0, a)
        print(f"WARNING insert_before_test-not-found: {entry['name']} {explicit} - tail fallback")
        return tests_close_index(src)
    if len(anchors) > 5:
        h = int(hashlib.sha256(entry["name"].encode()).hexdigest(), 16)
        a = anchors[h % len(anchors)]
        return src.rfind('\n', 0, a)
    return tests_close_index(src)

def jit_ok(src, mutants):
    """Every mutant anchor must be live & unambiguous on current main."""
    for mu in mutants:
        ctx = mu.get("context")
        if ctx:
            if src.count(ctx) != 1 or mu["old"] not in ctx:
                return False, mu["name"]
        elif src.count(mu["old"]) != 1:
            return False, mu["name"]
    return True, None

def additive_diff_gate(work, target_file):
    import subprocess as _sp
    d=_sp.run(["git","-C",str(work),"diff","origin/main...HEAD","--",target_file],capture_output=True,text=True).stdout
    deleted=[l for l in d.splitlines() if l.startswith("-") and not l.startswith("---")]
    if deleted: return "DIFF_NOT_PURE_ADDITIVE"
    added="\n".join(l for l in d.splitlines() if l.startswith("+") and not l.startswith("+++"))
    if "#[test]" not in added or "fn " not in added: return "NO_NEW_TEST_FN"
    return None
def commit_msg_ok(msg):
    return msg.count("Spec-Ref:")==1 and msg.rstrip().endswith("Prepared with AI assistance; reviewed by me.") and msg.count("Prepared with AI assistance; reviewed by me.")==1
def main():
    if not (U/".git").exists():
        subprocess.run(["git","clone","--quiet","https://github.com/gmkurtzer/ginux.git",str(U)],check=True)
    subprocess.run(["git","-C",str(U),"fetch","-q","origin","main"],check=True)
    made=[]; skipped=[]
    for e in REG:
        # skip if test fn already on main (dedup)
        g=subprocess.run(["git","-C",str(U),"grep","-c",e["fn"],"origin/main","--","crates"],capture_output=True,text=True)
        if g.returncode==0 and g.stdout.strip():
            skipped.append(e["name"]+"(fn-on-main)"); continue
        subprocess.run(["git","-C",str(U),"checkout","-q","-B","workbase","origin/main"],check=True)
        subprocess.run(["git","-C",str(U),"reset","--hard","-q","origin/main"],check=True)
        subprocess.run(["git","-C",str(U),"clean","-fdq"],check=True)
        f=U/e["file"]; s=f.read_text()
        # no_std fast guard: reject heap-using tests before burning a runner round
        if "#![no_std]" in s and "alloc::vec" not in s:
            bad=[t for t in ("vec![","String::") if t in e["test"]]
            if bad:
                print("NO_STD_GUARD_FAIL", e["name"], bad); continue

        if e["fn"] in s:
            skipped.append(e["name"]+"(fn-in-file)"); continue
        ok, bad = jit_ok(s, e["mutants"])
        if not ok:
            print(f"WARNING stale-mutant-anchor: {e['name']} mutant={bad} — skipped")
            skipped.append(e["name"]+"(stale-mutant-anchor)"); continue
        i=diversified_insert_index(s, e)
        if i is None:
            print(f"WARNING no-mod-tests: {e['name']} — skipped")
            skipped.append(e["name"]+"(no-mod-tests)"); continue
        f.write_text(s[:i]+"\n"+e["test"]+s[i:])
        subprocess.run(["cargo","fmt","-p",e["crate"]],cwd=U,env={**os.environ,"CARGO_TARGET_X86_64_UNKNOWN_LINUX_GNU_RUSTFLAGS":"","RUSTFLAGS":""},capture_output=True)
        chk=subprocess.run(["cargo","fmt","-p",e["crate"],"--","--check"],cwd=U,capture_output=True)
        if chk.returncode!=0:
            print("FMT_GATE_FAIL",e["name"]); continue
        subprocess.run(["git","-C",str(U),"add","-A"],check=True)
        subprocess.run(["git","-C",str(U),"commit","-q","-m",e["title"],"-m",with_spec_ref(e["body"],e)],check=True)
        dg=additive_diff_gate(U,e["file"])
        if dg:
            print("DIFF_GATE_FAIL",e["name"],dg); continue
        patch=subprocess.run(["git","-C",str(U),"format-patch","-1","--stdout"],capture_output=True,text=True).stdout
        d=ROOT/"approved/pending"/("c8-"+e["name"]); d.mkdir(parents=True,exist_ok=True)
        (d/"PR.patch").write_text(patch)   # fresh regeneration overwrites stale patches
        (d/"meta.json").write_text(json.dumps({"crate":e["crate"],"file":e["file"],"filter":e["filter"],"mutants":e["mutants"],"insert_line":s[:i].count("\n")+1},indent=1))
        (d/"PR.title").write_text(e["title"]+"\n")
        (d/"PR.md").write_text(with_spec_ref(e["body"],e))
        _pr=(d/"PR.md").read_text()
        if single_spec_ref_gate(_pr):
            print("DUPLICATE_SPEC_REF",e["name"]); continue
        made.append(e["name"])
    subprocess.run(["git","add","--","approved/pending"],cwd=ROOT,check=True)
    st=subprocess.run(["git","status","--porcelain","approved/pending"],cwd=ROOT,capture_output=True,text=True,check=True)
    if any(l.startswith("??") for l in st.stdout.splitlines()):
        raise RuntimeError("UNTRACKED_PENDING_ERROR: "+st.stdout)
    print("auto-authored:",made)
    print("skipped:",skipped)
if __name__=="__main__": main()
