#!/usr/bin/env python3
"""Register one piece in sand3d/queue.json: mt_register.py <id> <family> X Y Z <tri_budget>  (updates dims if id exists)."""
import json, sys
from pathlib import Path
q = Path(__file__).resolve().parents[1] / "sand3d" / "queue.json"
i, fam, x, y, z, tri = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7])
data = json.loads(q.read_text())
e = next((e for e in data if e["id"] == i), None)
if e is None:
    e = {"id": i, "family": fam, "out": f"{i}.glb", "dims_mm": [x, y, z], "joints": [], "tri_budget": tri}
    data.append(e)
else:
    e["dims_mm"] = [x, y, z]
q.write_text(json.dumps(data, indent=2) + "\n")
print("registered", e)
