#!/usr/bin/env python3
"""screen-stock — archive merged/stale/duplicate stock so reserves never repeat
main or go stale. A package is archived when its fork branch is gone or
ahead_by==0 (merged), or its test fn already exists on upstream main."""
import datetime, json, os, shutil, subprocess, urllib.request
import dedup
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
def api(tok,path):
    req=urllib.request.Request("https://api.github.com"+path,headers={"Authorization":"Bearer "+tok,"User-Agent":"screen","Accept":"application/vnd.github+json"})
    try: return json.load(urllib.request.urlopen(req,timeout=30))
    except Exception: return None
def _archive(d, arch):
    dest=arch/d.name
    if dest.exists():
        subprocess.run(["git","rm","-r","-q",str(d)],cwd=ROOT,capture_output=True)
        if d.exists(): shutil.rmtree(d)
    else:
        subprocess.run(["git","mv",str(d),str(dest)],cwd=ROOT,capture_output=True)
        if not dest.exists(): d.rename(dest)


def clean_registry():
    """Phase-12: archive every author-registry generator whose test fn is already
    merged on upstream main, so stock authors never re-propose merged work."""
    reg_p = ROOT / "team/scripts/author-registry.json"
    arch_p = ROOT / "team/scripts/author-registry-archive.json"
    try:
        reg = json.loads(reg_p.read_text())
    except Exception:
        return
    work = dedup.ensure_clone("/tmp/screen-upstream")
    subprocess.run(["git", "-C", str(work), "fetch", "-q", "origin", "main"], capture_output=True)
    keep, archived = [], json.loads(arch_p.read_text()) if arch_p.exists() else []
    seen_arch = {a.get("fn") for a in archived}
    for e in reg:
        g = subprocess.run(["git", "-C", str(work), "grep", "-c", e["fn"], "origin/main", "--", "crates"],
                           capture_output=True, text=True)
        if g.returncode == 0 and g.stdout.strip():
            if e["fn"] not in seen_arch:
                archived.append({"name": e.get("name"), "fn": e["fn"],
                                 "archived_utc": datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")})
        else:
            keep.append(e)
    if len(keep) != len(reg):
        reg_p.write_text(json.dumps(keep, indent=1))
        arch_p.write_text(json.dumps(archived, indent=1))
    print("registry: kept %d, archived %d total" % (len(keep), len(archived)))



def clean_registry():
    """Phase-12: archive every author-registry generator whose test fn is already
    merged on upstream main, so stock authors never re-propose merged work."""
    reg_p = ROOT / "team/scripts/author-registry.json"
    arch_p = ROOT / "team/scripts/author-registry-archive.json"
    try:
        reg = json.loads(reg_p.read_text())
    except Exception:
        return
    work = dedup.ensure_clone("/tmp/screen-upstream")
    subprocess.run(["git", "-C", str(work), "fetch", "-q", "origin", "main"], capture_output=True)
    keep, archived = [], json.loads(arch_p.read_text()) if arch_p.exists() else []
    seen_arch = {a.get("fn") for a in archived}
    for e in reg:
        g = subprocess.run(["git", "-C", str(work), "grep", "-c", e["fn"], "origin/main", "--", "crates"],
                           capture_output=True, text=True)
        if g.returncode == 0 and g.stdout.strip():
            if e["fn"] not in seen_arch:
                archived.append({"name": e.get("name"), "fn": e["fn"],
                                 "archived_utc": datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")})
        else:
            keep.append(e)
    if len(keep) != len(reg):
        reg_p.write_text(json.dumps(keep, indent=1))
        arch_p.write_text(json.dumps(archived, indent=1))
    print("registry: kept %d, archived %d total" % (len(keep), len(archived)))



def clean_registry():
    """Phase-12: archive every author-registry generator whose test fn is already
    merged on upstream main, so stock authors never re-propose merged work."""
    reg_p = ROOT / "team/scripts/author-registry.json"
    arch_p = ROOT / "team/scripts/author-registry-archive.json"
    try:
        reg = json.loads(reg_p.read_text())
    except Exception:
        return
    work = dedup.ensure_clone("/tmp/screen-upstream")
    subprocess.run(["git", "-C", str(work), "fetch", "-q", "origin", "main"], capture_output=True)
    keep, archived = [], json.loads(arch_p.read_text()) if arch_p.exists() else []
    seen_arch = {a.get("fn") for a in archived}
    for e in reg:
        g = subprocess.run(["git", "-C", str(work), "grep", "-c", e["fn"], "origin/main", "--", "crates"],
                           capture_output=True, text=True)
        if g.returncode == 0 and g.stdout.strip():
            if e["fn"] not in seen_arch:
                archived.append({"name": e.get("name"), "fn": e["fn"],
                                 "archived_utc": datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")})
        else:
            keep.append(e)
    if len(keep) != len(reg):
        reg_p.write_text(json.dumps(keep, indent=1))
        arch_p.write_text(json.dumps(archived, indent=1))
    print("registry: kept %d, archived %d total" % (len(keep), len(archived)))



def clean_registry():
    """Phase-12: archive every author-registry generator whose test fn is already
    merged on upstream main, so stock authors never re-propose merged work."""
    reg_p = ROOT / "team/scripts/author-registry.json"
    arch_p = ROOT / "team/scripts/author-registry-archive.json"
    try:
        reg = json.loads(reg_p.read_text())
    except Exception:
        return
    work = dedup.ensure_clone("/tmp/screen-upstream")
    subprocess.run(["git", "-C", str(work), "fetch", "-q", "origin", "main"], capture_output=True)
    keep, archived = [], json.loads(arch_p.read_text()) if arch_p.exists() else []
    seen_arch = {a.get("fn") for a in archived}
    for e in reg:
        g = subprocess.run(["git", "-C", str(work), "grep", "-c", e["fn"], "origin/main", "--", "crates"],
                           capture_output=True, text=True)
        if g.returncode == 0 and g.stdout.strip():
            if e["fn"] not in seen_arch:
                archived.append({"name": e.get("name"), "fn": e["fn"],
                                 "archived_utc": datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")})
        else:
            keep.append(e)
    if len(keep) != len(reg):
        reg_p.write_text(json.dumps(keep, indent=1))
        arch_p.write_text(json.dumps(archived, indent=1))
    print("registry: kept %d, archived %d total" % (len(keep), len(archived)))

def main():
    clean_registry()
    tok=os.environ.get("GH_TOKEN") or os.environ.get("PIPELINE_PAT") or subprocess.run(["gh","auth","token"],capture_output=True,text=True).stdout.strip()
    arch=ROOT/"approved/archive"; arch.mkdir(exist_ok=True)
    moved=[]
    work=dedup.ensure_clone("/tmp/screen-upstream")
    for d in sorted((ROOT/"approved/pending").iterdir()):
        n=d.name[3:]
        if dedup.already_on_main(work,d):
            _archive(d, arch)
            if not (arch/d.name).exists(): d.rename(arch/d.name)
            moved.append(n+"(fn-on-main)"); continue
        c=api(tok,f"/repos/gmkurtzer/ginux/compare/main...hafid-logic:tests/{n}")
        if c is not None and c.get("ahead_by",0)==0:
            _archive(d, arch)
            if not (arch/d.name).exists():
                d.rename(arch/d.name)
            moved.append(n)
    print("archived:",moved)
if __name__=="__main__": main()
