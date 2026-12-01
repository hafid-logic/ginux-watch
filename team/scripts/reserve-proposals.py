#!/usr/bin/env python3
"""reserve-proposals — attach a pre-filled PR title+body (English, GFM, AI footer)
to every PUSHED reserve as a one-click GitHub compare URL. Reads PR.title+PR.md
from approved/pending/c8-<name>/. Writes outbox/RESERVES.md + state/reserves.json.
Token: GH_TOKEN or PIPELINE_PAT. Never opens a PR (opening is always human).

Phase-4 (owner directive): Zero-Conflict Matrix. Each reserve carries its
target_file (from meta.json). RESERVES.md groups reserves by target file and
recommends a Conflict-Free Batch: at most ONE open PR per target file (and per
crate) at a time, so simultaneous owner openings never self-conflict."""
import json, os, re, subprocess, urllib.request, urllib.parse, datetime
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
def cfg():
    c={}
    for line in (ROOT/"config/pipeline-autopilot.yml").read_text().splitlines():
        line=line.split("#")[0].strip()
        if ":" in line:
            k,v=line.split(":",1); c[k.strip()]=v.strip()
    return c
def api(tok, path):
    req=urllib.request.Request("https://api.github.com"+path,
        headers={"Authorization":"Bearer "+tok,"Accept":"application/vnd.github+json","User-Agent":"reserve-proposals"})
    return json.load(urllib.request.urlopen(req, timeout=30))
def proposal_url(up, fo, branch, title, body):
    q=urllib.parse.urlencode({"quick_pull":"1","title":title,"body":body}, quote_via=urllib.parse.quote_plus)
    return f"https://github.com/{up}/compare/main...{fo}:{branch}?{q}"
# CUMULATIVE_RESERVES (phase36): a pushed reserve stays while its fork branch is
# ahead==1 and unmerged on upstream main, even after its pending dir is archived.
def main():
    c=cfg(); up=c["upstream"]; fork=c["fork"]; prefix=c["branch_prefix"]; stock=c["stock_dir"]
    fo=fork.split("/")[0]
    tok=os.environ.get("GH_TOKEN") or os.environ.get("PIPELINE_PAT")
    if not tok:
        tok=subprocess.run(["gh","auth","token"],capture_output=True,text=True).stdout.strip()
    opened={p["head"]["ref"] for p in api(tok,f"/repos/{up}/pulls?state=open&per_page=100") if p["user"]["login"]==c["author"]}
    pushed=[b["name"] for b in api(tok,f"/repos/{fork}/branches?per_page=100") if b["name"].startswith(prefix)]
    rows=[]
    for b in pushed:
        if b in opened: continue
        try:
            if api(tok,f"/repos/{up}/compare/main...{fo}:{b}").get("ahead_by",0)<=0: continue
        except Exception: continue
        d=ROOT/stock/("c8-"+b[len(prefix):])
        tf=d/"PR.title"; bf=d/"PR.md"; mf=d/"meta.json"
        if not (tf.exists() and bf.exists()): continue
        title=tf.read_text().strip(); body=bf.read_text()
        meta=json.loads(mf.read_text()) if mf.exists() else {}
        # Hunk-Disjoint: extract first @@ line from PR.patch for distance check
        hl = None
        pp = d/"PR.patch"
        if pp.exists():
            m = re.search(r"^@@ -(\d+)", pp.read_text(), re.M)
            if m: hl = int(m.group(1))
        rows.append({"branch":b,"title":title,"url":proposal_url(up,fo,b,title,body),
                     "crate":meta.get("crate","unknown"),"target_file":meta.get("file","unknown"),
                     "hunk_line":hl})
    # Hunk-Disjoint Conflict Check (phase 11): same-file reserves compatible
    # when injection hunks >= 15 lines apart. Same-crate different-file always safe.
    HUNK_MIN_DIST = 15
    by_file={}
    for r in rows: by_file.setdefault(r["target_file"],[]).append(r)
    batch=[]; seen_crate=set()
    def _hunk_disjoint(cand, cur):
        cl = cand.get("hunk_line"); cf = cand["target_file"]
        if cl is None: return False
        for b in cur:
            if b["target_file"] != cf: continue
            bl = b.get("hunk_line")
            if bl is None: return False
            if abs(cl - bl) < HUNK_MIN_DIST: return False
        return True
    for r in rows:
        same_file_in_batch = any(b["target_file"]==r["target_file"] for b in batch)
        if not same_file_in_batch and r["crate"] in seen_crate:
            continue
        if not same_file_in_batch:
            batch.append(r); seen_crate.add(r["crate"])
        elif _hunk_disjoint(r, batch):
            batch.append(r)
    out={"generated_utc":datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
         "reserves":rows,"conflict_free_batch":[r["branch"] for r in batch],
         "by_target_file":{f:[r["branch"] for r in rs] for f,rs in by_file.items()}}
    (ROOT/"state/reserves.json").write_text(json.dumps(out,indent=1))
    md=["# Reserves ready for owner to open (one click, pre-filled title+body)","",
        "Opening upstream is ALWAYS human. Each link opens GitHub's PR form pre-filled (English, GFM, AI footer). No manual copying.","",
        "## Zero-Conflict Matrix (phase 4)","",
        "**Rule (phase 11):** same-file reserves are batch-compatible when their injection hunks are ≥15 lines apart (Hunk-Disjoint). Same-crate different-file is always safe. Hold only when hunks overlap.","",
        "### Recommended Conflict-Free Batch (open these together)", ""]
    for r in batch:
        md += [f"- `{r['branch']}` ({r['crate']} → `{r['target_file']}`) — [Open]({r['url']})"]
    md += ["", "### All reserves grouped by target file", ""]
    for f, rs in sorted(by_file.items()):
        md += [f"#### `{f}`" + ("  ⚠ same-file conflict: open sequentially" if len(rs)>1 else "")]
        for r in rs:
            if r in batch:
                others = [b for b in batch if b["target_file"]==r["target_file"] and b["branch"]!=r["branch"]]
                if others:
                    ol = others[0].get("hunk_line"); rl = r.get("hunk_line")
                    ds = f"L{rl} vs L{ol}" if rl and ol else "disjoint"
                    mark = f" ✅ batch (Hunk-Disjoint: {ds})"
                else:
                    mark = " ✅ batch"
            else:
                mark = " ⏸ hold"
            md += [f"- `{r['branch']}`{mark} — [Open]({r['url']})"]
        md += [""]
    (ROOT/"outbox").mkdir(exist_ok=True)
    (ROOT/"outbox/RESERVES.md").write_text("\n".join(md))
    print(f"reserves with proposals: {len(rows)}; conflict-free batch: {[r['branch'] for r in batch]}")
if __name__=="__main__": main()
