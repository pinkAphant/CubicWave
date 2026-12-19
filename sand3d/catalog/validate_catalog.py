#!/usr/bin/env python3
"""Check world-catalog rows before they go to the model.

  python sand3d/catalog/validate_catalog.py sand3d/catalog/world_catalog_v1_b01.jsonl --repo .

Prints every problem; exit 1 if any. Checks schema, ids, dims-vs-prompt, materials, wording, near-duplicates.
--repo DIR collects every id CubicWave already has (work-order queues, sand3d/queue.json, programs, built
GLBs and .py outputs, the unmade wishlist, other catalog batches) and flags reuse. --existing FILE.tsv
takes a ready-made id list (first tab column) instead."""
import json, re, sys
from pathlib import Path

PRESETS = set("""oak walnut pine birch steel brushed_steel chrome aluminium brass copper painted_metal plastic
glossy_plastic rubber glass ceramic fabric velvet leather marble concrete bark leaf moss grass rock soil sand water
snow foam smoke fog light""".split())
MOUNTS = {"ceiling", "wall", "table", "shelf", "window", "bed", "roof", "cabinet_interior", "desk", "countertop", "air", "road", "floor", "hand"}
BANNED = re.compile(r"\b(never|don't|do not|cannot|can't|avoid|prohibited|forbidden)\b", re.I)
NAMES = re.compile(r"\b(gta|grand theft|vice city|liberty city|shenmue|runescape|long drive|rockstar|sega|jagex|"
                   r"coca[- ]?cola|coke|pepsi|sprite|fanta|doritos|lay'?s|pringles|cheetos|snickers|twix|m&m|hershey|"
                   r"kit ?kat|skittles|reese|heinz|campbell|tropicana|minute maid|red bull|monster energy|gatorade|"
                   r"rolex|casio|swatch|cartier|tiffany|iphone|samsung|sony|nintendo|game ?boy|playstation|xbox|"
                   r"walkman|ikea|kohler|american standard|little trees?|yankee|7-eleven|wawa|marlboro|zippo|bic|"
                   r"oreo|twinkie|slurpee|icee|jolly rancher|tic ?tac|altoids|trident|starburst)\b", re.I)
ID = re.compile(r"^[a-z][a-z0-9]*(_[a-z0-9]+)+$")
JOINT = re.compile(r"^[a-z][a-z0-9_]*$")
HEX = re.compile(r"#[0-9A-Fa-f]{6}\b")
MAT = re.compile(r"`([a-z_]+)` \(#[0-9A-Fa-f]{6}\)")
REQ = ["id", "category", "place", "style", "batch", "placement_class", "room_roles", "mount_surface",
       "dims_mm", "joints", "tri_budget", "tier", "prompt"]


def words(s):
    return set(w for w in re.split(r"[^a-z0-9]+", s.lower()) if len(w) > 2)


def repo_ids(root, skip):
    root = Path(root)
    ids = set()
    jsonls = list((root / "docs" / "metropolis-work-orders").glob("*.jsonl")) + list((root / "sand3d" / "catalog").glob("*.jsonl"))
    for f in jsonls:
        if f.resolve() in skip:
            continue
        for ln in f.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                ids.add(json.loads(ln).get("id"))
    for f in [root / "sand3d" / "queue.json", root / "out_sand3d_mashup" / "UNMADE_WISHLIST.json"]:
        if f.exists():
            ids |= set(re.findall(r'"id":\s*"([^"]+)"', f.read_text(encoding="utf-8")))
    for d, pat in [("sand3d/programs", "*.py"), ("out_sand3d_hf", "*.py"), ("out_sand3d", "*.glb"), ("out_sand3d_hf", "*.glb")]:
        ids |= {p.stem for p in (root / d).glob(pat)}
    ids.discard(None)
    return ids


def main():
    args = sys.argv[1:]
    existing = set()
    if "--repo" in args:
        i = args.index("--repo")
        root = args[i + 1]
        del args[i:i + 2]
        existing |= repo_ids(root, {Path(a).resolve() for a in args})
    if "--existing" in args:
        i = args.index("--existing")
        existing = {ln.split("\t", 1)[0] for ln in Path(args[i + 1]).read_text(encoding="utf-8").splitlines() if ln}
        del args[i:i + 2]
    probs, rows, seen = [], [], {}
    for f in args:
        for n, ln in enumerate(Path(f).read_text(encoding="utf-8").splitlines(), 1):
            if not ln.strip():
                continue
            where = f"{Path(f).name}:{n}"
            try:
                r = json.loads(ln)
            except Exception as e:
                probs.append(f"{where}: bad json {e}"); continue
            rows.append((where, r))
            miss = [k for k in REQ if k not in r]
            if miss:
                probs.append(f"{where}: missing {miss}"); continue
            i = r["id"]
            if not ID.match(i) or len(i) > 64:
                probs.append(f"{where}: bad id {i}")
            if i in seen:
                probs.append(f"{where}: duplicate id {i} (also {seen[i]})")
            seen[i] = where
            if i in existing:
                probs.append(f"{where}: id {i} already exists in CubicWave")
            if not ID.match(r["category"]) and not re.match(r"^[a-z]+$", r["category"]):
                probs.append(f"{where}: bad category {r['category']}")
            if r["placement_class"] not in ("metric", "c12"):
                probs.append(f"{where}: placement_class {r['placement_class']}")
            if r["tier"] != "7b-auto":
                probs.append(f"{where}: tier must be 7b-auto")
            if r["mount_surface"] not in MOUNTS:
                probs.append(f"{where}: mount_surface {r['mount_surface']}")
            if not isinstance(r["room_roles"], list) or not (1 <= len(r["room_roles"]) <= 4):
                probs.append(f"{where}: room_roles 1-4 strings")
            d = r["dims_mm"]
            if not (isinstance(d, list) and len(d) == 3 and all(isinstance(x, int) and x >= 10 for x in d)):
                probs.append(f"{where}: dims_mm must be 3 ints >= 10: {d}")
            else:
                tag = f"{d[0]}x{d[1]}x{d[2]} mm"
                pre = "C12 " if r["placement_class"] == "c12" else "Metric "
                if not r["prompt"].startswith(pre + tag):
                    probs.append(f"{where}: prompt must start '{pre}{tag}'")
            if "real_dims_mm" in r:
                rd = r["real_dims_mm"]
                if not (isinstance(rd, list) and len(rd) == 3 and all(isinstance(x, (int, float)) and x > 0 for x in rd)):
                    probs.append(f"{where}: real_dims_mm must be 3 positive numbers")
            tb = r["tri_budget"]
            if not (isinstance(tb, int) and 120 <= tb <= 2600):
                probs.append(f"{where}: tri_budget {tb} not in 120..2600")
            j = r["joints"]
            if not isinstance(j, list) or any(not JOINT.match(x) for x in j) or len(set(j)) != len(j):
                probs.append(f"{where}: bad joints {j}")
            p = r["prompt"]
            if not (140 <= len(p) <= 760):
                probs.append(f"{where}: prompt length {len(p)} not in 140..760")
            if "z=0" not in p:
                probs.append(f"{where}: prompt must say seated at z=0")
            for jn in j:
                if f"s3d.joint('{jn}'" not in p and f"`{jn}`" not in p:
                    probs.append(f"{where}: joint {jn} not named in prompt")
            if "s3d.joint" in p and not j:
                probs.append(f"{where}: prompt names a joint but joints is empty")
            mats = MAT.findall(p)
            if len(mats) < 2:
                probs.append(f"{where}: needs >=2 `material` (#hex) callouts, found {len(mats)}")
            bad = [m for m in mats if m not in PRESETS]
            if bad:
                probs.append(f"{where}: unknown materials {bad}")
            if BANNED.search(p):
                probs.append(f"{where}: banned word '{BANNED.search(p).group(0)}' (positive prose only)")
            m = NAMES.search(p + " " + i)
            if m:
                probs.append(f"{where}: brand/game name '{m.group(0)}'")
    # near-duplicates within a category: same word set in the id
    bycat = {}
    for where, r in rows:
        if "id" in r and "category" in r:
            bycat.setdefault(r["category"], []).append((where, r))
    for cat, lst in bycat.items():
        sig = {}
        for where, r in lst:
            k = frozenset(r["id"].split("_"))
            if k in sig:
                probs.append(f"{where}: near-duplicate id word set of {sig[k]}")
            sig[k] = r["id"]
        for a in range(len(lst)):
            wa = words(lst[a][1]["prompt"])
            for b in range(a + 1, len(lst)):
                wb = words(lst[b][1]["prompt"])
                if wa and wb and len(wa & wb) / len(wa | wb) > 0.82:
                    probs.append(f"{lst[b][0]}: prompt near-duplicate of {lst[a][1]['id']}")
    for x in probs:
        print(x)
    print(f"{len(rows)} rows, {len(probs)} problems")
    sys.exit(1 if probs else 0)


if __name__ == "__main__":
    main()
