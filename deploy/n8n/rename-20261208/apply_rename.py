#!/usr/bin/env python3
"""Apply the n8n workflow rename + Doc Note from rename_map.json.

Dry-run by default. Run ON THE DROPLET (needs /opt/jarvis/secrets/*.env and
localhost API). See PROPOSAL.md.

  python3 apply_rename.py                 # dry-run, both instances
  python3 apply_rename.py --inst 5678     # dry-run, one instance
  python3 apply_rename.py --apply --inst 5678   # execute on 5678
  python3 apply_rename.py --apply               # execute on both

Safety: GET+JSON backup of every touched workflow to ./bak-<ts>/<inst>/<id>.json
before any PUT. Active workflows are re-published so they stay active. Only the
name and a single 'Doc Note (auto)' sticky are changed; triggers/logic untouched.
Idempotent: re-running updates the note in place, never duplicates it.
"""
import json, os, sys, time, uuid, urllib.request, urllib.error, argparse

SEC = "/opt/jarvis/secrets/"
KEYFILE = {"5678": "n8n-api.env", "5679": "n8n2-api.env"}
NOTE_NODE = "Doc Note (auto)"
SETTINGS_KEEP = ("saveExecutionProgress","saveManualExecutions","saveDataErrorExecution",
                 "saveDataSuccessExecution","executionTimeout","errorWorkflow","timezone",
                 "executionOrder","callerPolicy","callerIds","timeSavedPerExecution","availableInMCP")

def api_key(inst):
    for l in open(SEC + KEYFILE[inst]):
        if l.startswith("N8N_API_KEY="):
            return l.split("=", 1)[1].strip().strip('"')
    raise SystemExit("no key for " + inst)

def call(inst, key, method, path, body=None):
    req = urllib.request.Request(
        f"http://127.0.0.1:{inst}/api/v1{path}", method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"X-N8N-API-KEY": key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as f:
        return json.loads(f.read() or b"{}")

def upsert_note(nodes, note):
    """Return (nodes, changed_bool). Update existing auto note or add one top-left."""
    for n in nodes:
        if n.get("name") == NOTE_NODE and n.get("type", "").endswith("stickyNote"):
            if (n.get("parameters") or {}).get("content") == note:
                return nodes, False
            n.setdefault("parameters", {})["content"] = note
            return nodes, True
    real = [n for n in nodes if not n.get("type", "").endswith("stickyNote") and n.get("position")]
    if real:
        minx = min(n["position"][0] for n in real); miny = min(n["position"][1] for n in real)
        pos = [minx - 40, miny - 260]
    else:
        pos = [0, 0]
    nodes.append({
        "parameters": {"content": note, "height": 220, "width": 360, "color": 5},
        "id": str(uuid.uuid4()), "name": NOTE_NODE,
        "type": "n8n-nodes-base.stickyNote", "typeVersion": 1, "position": pos})
    return nodes, True

def run(inst, rows, apply, bakdir):
    key = api_key(inst)
    os.makedirs(f"{bakdir}/{inst}", exist_ok=True)
    ok = skip = fail = 0
    for r in rows:
        i = r["id"]
        try:
            w = call(inst, key, "GET", f"/workflows/{i}")
        except urllib.error.HTTPError as e:
            if e.code == 404:  # id not present on this instance
                continue
            raise
        json.dump(w, open(f"{bakdir}/{inst}/{i}.json", "w"), ensure_ascii=False)
        new_name = r["new"]
        nodes, note_changed = upsert_note(list(w["nodes"]), r["note"])
        name_changed = w["name"] != new_name
        if not name_changed and not note_changed:
            skip += 1; continue
        if not apply:
            tag = ("rename " if name_changed else "") + ("note" if note_changed else "")
            print(f"DRY  {inst} {i} [{tag.strip()}] {w['name']!r} -> {new_name!r}")
            ok += 1; continue
        S = {k: v for k, v in (w.get("settings") or {}).items() if k in SETTINGS_KEEP}
        body = {"name": new_name, "nodes": nodes, "connections": w["connections"], "settings": S}
        if w.get("staticData"):
            body["staticData"] = w["staticData"]
        u = call(inst, key, "PUT", f"/workflows/{i}?publishIfActive=false", body)
        if w.get("active"):
            call(inst, key, "POST", f"/workflows/{i}/publish",
                 {"versionId": u["versionId"], "name": new_name[:60],
                  "description": "Rename + Doc Note (apply_rename.py 2026-12-08), no logic change"})
        a = call(inst, key, "GET", f"/workflows/{i}")
        good = a["name"] == new_name and bool(a.get("active")) == bool(w.get("active"))
        print(("OK  " if good else "CHK ") + f"{inst} {i} {'active' if a.get('active') else 'inactive'} {a['name']!r}")
        ok += 1 if good else 0; fail += 0 if good else 1
    print(f"== {inst}: applied/dry={ok} skipped={skip} failed={fail}")
    return fail

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--inst", choices=["5678", "5679"])
    ap.add_argument("--map", default=os.path.join(os.path.dirname(__file__), "rename_map.json"))
    a = ap.parse_args()
    rows = json.load(open(a.map))
    bakdir = f"./bak-{time.strftime('%Y%m%dT%H%M%S')}"
    insts = [a.inst] if a.inst else ["5678", "5679"]
    if a.apply:
        os.makedirs(bakdir, exist_ok=True)
        print("APPLY mode, backups ->", bakdir)
    else:
        print("DRY-RUN (no changes). Use --apply to execute.")
    fails = 0
    for inst in insts:
        fails += run(inst, [r for r in rows if r["inst"] == inst], a.apply, bakdir)
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
