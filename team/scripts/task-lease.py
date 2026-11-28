#!/usr/bin/env python3
"""task-lease — phase-14 task-level lease (one behavior contract per task).
The unit of work is a single contract (package), never a whole crate.
Lease at claim time; release at DELIVERY REGISTRATION (proof approved into
state/proven.json by the runner prover), not at runner completion.
State: team/tasks/leases.json. Every event lands in state/pipeline-log.jsonl
so lease->delivery agent time is measurable. Unused leases expire after 24h
via sweep() so parallel sessions cannot deadlock the queue."""
import json, sys, datetime
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
LEASES = ROOT / "team/tasks/leases.json"
LOG = ROOT / "state/pipeline-log.jsonl"

def _now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def _log(rec):
    rec.setdefault("ts", _now())
    with LOG.open("a") as f:
        f.write(json.dumps(rec) + "\n")

def _load():
    if LEASES.exists():
        try:
            return json.loads(LEASES.read_text())
        except Exception:
            pass
    return {}

def _save(d):
    LEASES.parent.mkdir(parents=True, exist_ok=True)
    LEASES.write_text(json.dumps(d, indent=1, sort_keys=True))

def lease(task_id, agent="agent", crate="", behavior="", force=False):
    d = _load()
    cur = d.get(task_id)
    if cur and cur.get("status") == "active" and not force:
        print("LEASE-EXISTS", task_id, "held by", cur.get("agent"), "since", cur.get("leased_utc"))
        return False
    d[task_id] = {"agent": agent, "crate": crate, "behavior": behavior,
                  "leased_utc": _now(), "status": "active"}
    _save(d)
    _log({"event": "lease", "task": task_id, "agent": agent, "crate": crate})
    print("LEASED", task_id)
    return True

def release(task_id, status="delivered"):
    d = _load()
    cur = d.get(task_id)
    if not cur:
        return False
    cur["status"] = status
    cur["delivered_utc"] = _now()
    _save(d)
    _log({"event": "lease-released", "task": task_id, "status": status,
          "held_s": _held_s(cur.get("leased_utc"))})
    print("RELEASED", task_id, status)
    return True

def sweep(max_age_s=86400):
    d = _load()
    n = 0
    for k, v in d.items():
        if v.get("status") == "active" and _held_s(v.get("leased_utc")) > max_age_s:
            v["status"] = "expired"
            n += 1
    if n:
        _save(d)
    print("swept", n)
    return n

def _held_s(leased):
    try:
        t = datetime.datetime.strptime(leased, "%Y-%m-%dT%H:%M:%SZ")
        return (datetime.datetime.now(datetime.timezone.utc) - t.replace(tzinfo=datetime.timezone.utc)).total_seconds()
    except Exception:
        return 0

def active():
    return {k: v for k, v in _load().items() if v.get("status") == "active"}

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "lease":
        lease(sys.argv[2], agent=sys.argv[3] if len(sys.argv) > 3 else "agent",
              crate=sys.argv[4] if len(sys.argv) > 4 else "")
    elif cmd == "release":
        release(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "delivered")
    elif cmd == "sweep":
        sweep()
    elif cmd == "list":
        print(json.dumps(active(), indent=1))
    else:
        print("usage: task-lease.py lease|release|sweep|list ...")
