#!/usr/bin/env python3
"""status-line — generated report numbers (no copied values). Lines 1,2,4 sources."""
import json, os, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def sh(*a):
    return subprocess.run(a,cwd=ROOT,capture_output=True,text=True,timeout=8).stdout.strip()
def api(tok,path):
    import urllib.request
    req=urllib.request.Request("https://api.github.com"+path,headers={"Authorization":"Bearer "+tok,"Accept":"application/vnd.github+json","User-Agent":"status"})
    return json.load(urllib.request.urlopen(req,timeout=8))
def main():
    tok=os.environ.get("GH_TOKEN") or os.environ.get("PIPELINE_PAT") or ""
    watch=sh("git","rev-parse","--short","origin/main") or "غير_مقاس"
    up=sh("git","ls-remote","https://github.com/gmkurtzer/ginux.git","refs/heads/main")[:8] or "غير_مقاس"
    opened=merged="غير_مقاس"
    if tok:
        try:
            opened=api(tok,"/search/issues?q=repo:gmkurtzer/ginux+is:pr+is:open+author:hafid-logic&per_page=1")["total_count"]
            merged=api(tok,"/search/issues?q=repo:gmkurtzer/ginux+is:pr+is:merged+author:hafid-logic&per_page=1")["total_count"]
        except Exception: pass
    prov=json.loads((ROOT/"state/proven.json").read_text()) if (ROOT/"state/proven.json").exists() else {}
    res=json.loads((ROOT/"state/reserves.json").read_text()) if (ROOT/"state/reserves.json").exists() else {}
    pushed={x["branch"][6:] for x in res.get("reserves",[])}
    proven_true=[k[3:] for k,v in prov.items() if v.get("proven")]
    unpushed=sum(1 for n in proven_true if n not in pushed)
    reserves=len(res.get("reserves",[]))
    print(f"watch={watch} upstream={up}")
    print(f"open={opened} reserves={reserves} proven_unpushed={unpushed} merged_cumulative={merged}")
    return 0
if __name__=="__main__": sys.exit(main())
