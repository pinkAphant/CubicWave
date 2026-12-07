"""Focused WO-C12-020..024 recipe and isolated asset validation.

Default mode validates recipe determinism and assembly contracts. --build also
exports each queue fragment through the existing piece gate and Khronos validator
without reading/writing sand3d/queue.json or out_sand3d/manifest.json.
"""
import argparse
import importlib.util
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GENERATOR = ROOT / "sand3d/recipes/generate_c12_020_024.py"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Ex:
    def __init__(self, a, b=0, k=0):
        self.a, self.b, self.k = a, b, k

    def canon(self):
        a, b, k = self.a, self.b, self.k
        while k and a % 2 == 0 and b % 2 == 0:
            a, b, k = a // 2, b // 2, k - 1
        return Ex(a, b, k)

    def __add__(self, other):
        k = max(self.k, other.k)
        return Ex((self.a << (k - self.k)) + (other.a << (k - other.k)),
                  (self.b << (k - self.k)) + (other.b << (k - other.k)), k).canon()

    def __neg__(self):
        return Ex(-self.a, -self.b, self.k)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        return Ex(self.a * other.a + 3 * self.b * other.b,
                  self.a * other.b + self.b * other.a, self.k + other.k).canon()

    def __eq__(self, other):
        return isinstance(other, Ex) and (self.a, self.b, self.k) == (other.a, other.b, other.k)

    def value(self):
        return (self.a + self.b * math.sqrt(3)) / (1 << self.k)


COS = [Ex(1), Ex(0, 1, 1), Ex(1, 0, 1), Ex(0), Ex(-1, 0, 1), Ex(0, -1, 1),
       Ex(-1), Ex(0, 1, 1), Ex(-1, 0, 1), Ex(0), Ex(1, 0, 1), Ex(0, 1, 1)]
SIN = [Ex(0), Ex(1, 0, 1), Ex(0, 1, 1), Ex(1), Ex(0, 1, 1), Ex(1, 0, 1),
       Ex(0), Ex(0, -1, 1), Ex(0, -1, 1), Ex(-1), Ex(0, -1, 1), Ex(0, 1, 1)]


def rotate(point, yaw):
    x, z = point
    return x * COS[yaw] - z * SIN[yaw], x * SIN[yaw] + z * COS[yaw]


def module_bounds(item, entries_by_id):
    """Return the world-plan AABB of a placed module in millimetres."""
    dims = entries_by_id[item["asset"]]["dims_mm"]
    half_w, half_d = dims[0] / 2, dims[1] / 2
    angle = item["pose_mm"]["yaw"] * math.pi / 6
    cos, sin = math.cos(angle), math.sin(angle)
    corners = [(item["pose_mm"]["x_mm"] + x * cos - y * sin,
                item["pose_mm"]["z_ground_mm"] + x * sin + y * cos)
               for x, y in ((-half_w, -half_d), (-half_w, half_d),
                            (half_w, -half_d), (half_w, half_d))]
    return (min(p[0] for p in corners), min(p[1] for p in corners),
            max(p[0] for p in corners), max(p[1] for p in corners))


def overlap_area(a, b):
    return (max(0.0, min(a[2], b[2]) - max(a[0], b[0])) *
            max(0.0, min(a[3], b[3]) - max(a[1], b[1])))


def validate_tower_envelopes(tower, entries_by_id):
    """Keep furnished modules on solid floor cells and clear of reservations."""
    errors = []
    checked_roles = {"deterministic-furniture", "restroom", "service-room"}
    for storey in range(tower["storeyCount"]):
        storey_modules = [m for m in tower["modules"] if m.get("storey") == storey]
        floor_cells = [module_bounds(m, entries_by_id) for m in storey_modules
                       if m["role"] in ("occupied-floor", "uncapped-stair-landing")]
        furnished = [m for m in storey_modules if m["role"] in checked_roles]
        for item in furnished:
            bounds = module_bounds(item, entries_by_id)
            area = (bounds[2] - bounds[0]) * (bounds[3] - bounds[1])
            covered = sum(overlap_area(bounds, cell) for cell in floor_cells)
            if area - covered > 1e-6:
                pose = item["pose_mm"]
                errors.append(
                    f"tower storey {storey}: {item['role']} {item['asset']} at "
                    f"{(pose['x_mm'], pose['z_ground_mm'])} crosses the usable floor-cell envelope")
            for shaft in tower["reservedShafts"]:
                if storey not in shaft["storeys"]:
                    continue
                centers = shaft.get("cellCentersMm") or [shaft["cellCenterMm"]]
                for cx, cy in centers:
                    shaft_cell = (cx - 1500, cy - 1500, cx + 1500, cy + 1500)
                    if overlap_area(bounds, shaft_cell) > 1e-6:
                        errors.append(
                            f"tower storey {storey}: {item['asset']} occupies reserved shaft "
                            f"{shaft['id']} at {(cx, cy)}")
        packs = [m for m in storey_modules if m["role"] == "deterministic-furniture"]
        for index, first in enumerate(packs):
            for second in packs[index + 1:]:
                if overlap_area(module_bounds(first, entries_by_id),
                                module_bounds(second, entries_by_id)) > 1e-6:
                    errors.append(f"tower storey {storey}: furniture packs have positive-area overlap")
    return errors


def canonical_ring():
    base = (Ex(750), Ex(0, 250))
    mids = {yaw: rotate(base, yaw - 1) for yaw in (1, 5, 9)}
    pose, centers = ((Ex(0), Ex(0)), 0), []
    for _ in range(6):
        (px, pz), yaw = pose
        centers.append(((px.a, px.b, px.k), (za := pz.a, pz.b, pz.k), yaw))
        target_yaw = (1 + yaw) % 12
        local = mids[(target_yaw - yaw) % 12]
        world = rotate(local, yaw)
        target = (px + world[0], pz + world[1])
        new_yaw = (target_yaw + 6 - 9) % 12
        own = rotate(mids[9], new_yaw)
        pose = ((target[0] - own[0], target[1] - own[1]), new_yaw)
    assert pose == ((Ex(0), Ex(0)), 0), "canonical ring itself did not close"
    return centers


def validate_recipes(gen):
    errors = []
    fragments = gen.FRAGMENTS
    all_entries = [entry for entries in fragments.values() for entry in entries]
    ids = [entry["id"] for entry in all_entries]
    if len(ids) != len(set(ids)):
        errors.append("duplicate asset ids across queue fragments")
    for entry in all_entries:
        if not (ROOT / "sand3d/programs" / f"{entry['id']}.py").exists():
            errors.append(f"missing program for {entry['id']}")
        if not isinstance(entry["dims_mm"], list) or len(entry["dims_mm"]) != 3:
            errors.append(f"invalid dimensions for {entry['id']}")
        if not isinstance(entry["joints"], list):
            errors.append(f"joints must be an array for {entry['id']}")

    recipes = {
        "urban-service-roof": gen.roof_recipes()[0],
        "triangle-ring": gen.roof_recipes()[1],
        "tower": gen.tower_recipe(),
        "open-office": gen.floor_pack("open-office", "c12_tower_interior_open_office_6x6"),
        "cellular-office": gen.floor_pack("cellular-office", "c12_tower_interior_cellular_office_6x6"),
        "meeting-service": gen.floor_pack("meeting-service", "c12_tower_interior_meeting_6x6"),
        "hotel": gen.hotel_recipe(),
        "guest-floor": gen.guest_floor(),
    }
    for name, recipe in recipes.items():
        again = {
            "urban-service-roof": lambda: gen.roof_recipes()[0],
            "triangle-ring": lambda: gen.roof_recipes()[1],
            "tower": gen.tower_recipe,
            "open-office": lambda: gen.floor_pack("open-office", "c12_tower_interior_open_office_6x6"),
            "cellular-office": lambda: gen.floor_pack("cellular-office", "c12_tower_interior_cellular_office_6x6"),
            "meeting-service": lambda: gen.floor_pack("meeting-service", "c12_tower_interior_meeting_6x6"),
            "hotel": gen.hotel_recipe,
            "guest-floor": gen.guest_floor,
        }[name]()
        if json.dumps(recipe, sort_keys=True) != json.dumps(again, sort_keys=True):
            errors.append(f"non-deterministic recipe {name}")
        for item in recipe["modules"]:
            if item["asset"] not in ids:
                errors.append(f"{name}: unknown asset {item['asset']}")
            yaw = item["pose_mm"]["yaw"]
            if isinstance(yaw, bool) or not isinstance(yaw, int) or not 0 <= yaw <= 11:
                errors.append(f"{name}: invalid C12 yaw {yaw!r} on {item['asset']}")
            if "storey" in item and (isinstance(item["storey"], bool) or not isinstance(item["storey"], int)):
                errors.append(f"{name}: invalid storey {item['storey']!r} on {item['asset']}")
            for axis, key in (("x", "x_mm"), ("up", "up_mm"), ("z_ground", "z_ground_mm")):
                coefficient = item["pose_mm_exact"][axis]
                exact_value = (coefficient["a"] + coefficient["b"] * math.sqrt(3)) / (2 ** coefficient["k"])
                if abs(exact_value - item["pose_mm"][key]) > 1e-6:
                    errors.append(f"{name}: exact/float pose mismatch on {item['asset']} {axis}")

    ring = recipes["triangle-ring"]["modules"]
    expected = canonical_ring()
    actual = []
    for item in ring:
        x, z = item["pose_mm_exact"]["x"], item["pose_mm_exact"]["z_ground"]
        actual.append(((x["a"], x["b"], x["k"]), (z["a"], z["b"], z["k"]), item["pose_mm"]["yaw"]))
    if actual != expected:
        errors.append(f"triangle ring differs from canonical zero-drift closure: {actual} != {expected}")

    tower = recipes["tower"]
    if len(tower["storeyInterfaces"]) != 12 or tower["storeyCount"] != 12:
        errors.append("tower does not declare exactly 12 occupied storeys")
    for storey in range(12):
        storey_modules = [m for m in tower["modules"] if m.get("storey") == storey]
        packs = [m for m in storey_modules if m["role"] == "deterministic-furniture"]
        real_packs = [m for m in packs if m["asset"].startswith("c12_tower_interior_")
                      and m["asset"].endswith("_6x6")]
        if storey < 8 and len(real_packs) < 2:
            errors.append(f"tower lower storey {storey} is under-furnished")
        if storey >= 8 and not real_packs:
            errors.append(f"tower upper storey {storey} lacks a real 6x6 furniture pack")
        if storey >= 8:
            for role in ("restroom", "service-room"):
                if sum(m["role"] == role for m in storey_modules) != 1:
                    errors.append(f"tower upper storey {storey} lacks its {role} support module")
        interface = tower["storeyInterfaces"][storey]
        if interface["walkingSurfaceMm"] != storey * 3000 + 200:
            errors.append(f"tower storey {storey} walking datum mismatch")
    if sum(m.get("storey") == 11 and m["asset"] == "c12_tower_interior_mechanical_6x6"
           for m in tower["modules"]) != 1:
        errors.append("tower storey 11 must retain exactly one mechanical pack")
    entries_by_id = {entry["id"]: entry for entry in all_entries}
    errors.extend(validate_tower_envelopes(tower, entries_by_id))
    stair_count = sum(m["asset"] == "c12_tower_stair_3x3" for m in tower["modules"])
    if stair_count != 11 or not any(m["asset"] == "c12_roof_urban_access_3x3" for m in tower["modules"]):
        errors.append("tower vertical route does not contain 11 stock flights plus roof access")
    for storey in range(12):
        storey_modules = [m for m in tower["modules"] if m.get("storey") == storey]
        stairs = [m for m in storey_modules if m["role"] == "vertical-circulation"]
        columns = [m for m in storey_modules if m["role"] == "structural-support"]
        for stair in stairs:
            for column in columns:
                if overlap_area(module_bounds(stair, entries_by_id), module_bounds(column, entries_by_id)) > 1e-6:
                    errors.append(f"tower storey {storey}: structural column overlaps the stair walking envelope")
    for shaft in tower["reservedShafts"] + recipes["hotel"]["reservedShafts"]:
        if shaft.get("geometrySuppliedHere") is not False:
            errors.append(f"reserved shaft {shaft['id']} was accidentally filled by this worker")

    guest = recipes["guest-floor"]
    rooms = [m for m in guest["modules"] if m["role"] == "furnished-guest-room"]
    structures = [m for m in guest["modules"] if m["role"] == "guest-room-structure"]
    curtains = [m for m in guest["modules"] if m["role"] == "working-window-curtains"]
    if len(rooms) != 6 or len(structures) != 6 or len(curtains) != 6:
        errors.append("guest floor must contain six structural floors, six rooms and six curtain packs")
    if len({(m["pose_mm"]["x_mm"], m["pose_mm"]["z_ground_mm"]) for m in rooms}) != 6:
        errors.append("guest floor contains duplicate room positions")
    variants = {m["asset"] for m in rooms}
    required_variants = {"c12_hotel_room_standard_6x9", "c12_hotel_room_accessible_6x9", "c12_hotel_room_adjoining_6x9"}
    if variants != required_variants:
        errors.append(f"guest floor variants incomplete: {variants}")
    for index, room in enumerate(rooms):
        pose = room["pose_mm"]
        matching_floors = [m for m in structures if m["pose_mm"] == {
            "x_mm": pose["x_mm"], "up_mm": 0, "z_ground_mm": pose["z_ground_mm"], "yaw": pose["yaw"]}]
        if len(matching_floors) != 1:
            errors.append(f"guest room {room['asset']} does not have exactly one aligned structural floor")
        if pose["yaw"] not in (0, 6):
            errors.append(f"guest room {room['asset']} has unsupported orientation {pose['yaw']}")
            continue
        expected_curtain_y = pose["z_ground_mm"] + (-4300 if pose["yaw"] == 0 else 4300)
        matching_curtains = [m for m in curtains if m["pose_mm"] == {
            "x_mm": pose["x_mm"], "up_mm": 900, "z_ground_mm": expected_curtain_y, "yaw": pose["yaw"]}]
        if len(matching_curtains) != 1:
            errors.append(f"guest room {room['asset']} does not have exactly one curtain at the rear glazing")
        if guest["roomSchedule"][index].get("windowWidthMm") != 3000:
            errors.append(f"guest room {room['asset']} does not declare the authored 3000 mm window")
    for asset in sorted(required_variants):
        program = load(f"c12_meta_{asset}", ROOT / "sand3d/programs" / f"{asset}.py")
        window = program.PIECE_META["scene_extras"].get("windowClearMm")
        if window != [3000, 1900]:
            errors.append(f"{asset} window geometry contract is {window}, expected [3000, 1900]")

    curtain_entries = [e for e in fragments["hotel-guest-floors"] if e["id"].startswith("c12_curtain_")]
    for entry in curtain_entries:
        if len(entry["joints"]) != 2:
            errors.append(f"curtain {entry['id']} lacks independent left/right joints")
        if entry["dims_mm"][0] != 5700:
            errors.append(f"curtain {entry['id']} rail does not fit the authored 5700 mm bay")
        program = load(f"c12_meta_{entry['id']}", ROOT / "sand3d/programs" / f"{entry['id']}.py")
        travel = program.PIECE_META["scene_extras"].get("travelMm")
        if travel != 1350:
            errors.append(f"curtain {entry['id']} travel is {travel}, expected 1350 mm")
        # Closed folds reach +/-1475 mm; at full travel their outermost stack
        # reaches +/-2825 mm, inside the rail/finial envelope at +/-2850 mm.
        if 1475 + travel > 2850:
            errors.append(f"curtain {entry['id']} open stacks cross the room bay")
    if not any(e["id"] == "c12_hotel_room_adjoining_6x9" and len(e["joints"]) == 4 for e in fragments["hotel-guest-floors"]):
        errors.append("adjoining room must have entry, bathroom and both side-door joints")

    for name in ("hotel", "guest-floor"):
        for item in recipes[name]["modules"]:
            if item["role"] in ("flush-corridor-finish", "flush-guest-corridor"):
                if item["pose_mm"]["up_mm"] != 180:
                    errors.append(f"{name}: corridor finish must be based at Z=180 mm")
            if item["role"] in ("ground-floor", "guest-room-structure") and item["pose_mm"]["up_mm"] != 0:
                errors.append(f"{name}: structural floor must be based at Z=0 mm")
            if item["role"] == "furnished-guest-room" and item["pose_mm"]["up_mm"] != 200:
                errors.append(f"{name}: room and corridor walking surfaces must meet at Z=200 mm")

    expected_voids = {
        "reserved-elevator-void": [(10500, 0)],
        "reserved-escalator-void": [(10500, -9000), (10500, -6000), (10500, -3000)],
    }
    actual_voids = {}
    entries_by_id = {entry["id"]: entry for entry in all_entries}
    for name in ("hotel", "guest-floor"):
        modules = recipes[name]["modules"]
        actual_voids[name] = {
            role: sorted((m["pose_mm"]["x_mm"], m["pose_mm"]["z_ground_mm"])
                         for m in modules if m["role"] == role)
            for role in expected_voids
        }
        if actual_voids[name] != expected_voids:
            errors.append(f"{name}: reserved shaft void cells differ: {actual_voids[name]}")
        for item in modules:
            if item["role"] in expected_voids and item["asset"] != "c12_tower_floor_void_3x3":
                errors.append(f"{name}: reserved shaft contains non-void asset {item['asset']}")
        # Check actual module footprints, not just metadata. Touching a shaft
        # boundary is allowed; any positive-area overlap is not.
        for item in modules:
            if item["role"] in expected_voids:
                continue
            dims = entries_by_id[item["asset"]]["dims_mm"]
            half_w, half_d = dims[0] / 2, dims[1] / 2
            angle = item["pose_mm"]["yaw"] * math.pi / 6
            cos, sin = math.cos(angle), math.sin(angle)
            corners = [(item["pose_mm"]["x_mm"] + x * cos - y * sin,
                        item["pose_mm"]["z_ground_mm"] + x * sin + y * cos)
                       for x, y in ((-half_w, -half_d), (-half_w, half_d),
                                    (half_w, -half_d), (half_w, half_d))]
            xmin, xmax = min(p[0] for p in corners), max(p[0] for p in corners)
            ymin, ymax = min(p[1] for p in corners), max(p[1] for p in corners)
            for cells in expected_voids.values():
                for cx, cy in cells:
                    if min(xmax, cx + 1500) - max(xmin, cx - 1500) > 1e-6 and \
                       min(ymax, cy + 1500) - max(ymin, cy - 1500) > 1e-6:
                        errors.append(f"{name}: {item['role']} {item['asset']} occupies reserved shaft at {(cx, cy)}")
    if actual_voids["hotel"] != actual_voids["guest-floor"]:
        errors.append("ground hotel and guest floor shaft coordinates are not aligned")
    hotel_shafts = {s["id"]: s for s in recipes["hotel"]["reservedShafts"]}
    for shaft in guest["reservedShafts"]:
        other = hotel_shafts.get(shaft["id"], {})
        for key in ("cellCenterMm", "footprintMm", "ownerWorkOrder"):
            if shaft.get(key) != other.get(key):
                errors.append(f"hotel shaft {shaft['id']} has mismatched {key}")
    luggage = next(route for route in recipes["hotel"]["routes"] if route["id"] == "luggage-service")
    for start, end in zip(luggage["points_mm"], luggage["points_mm"][1:]):
        if start[0] != end[0] and start[2] != end[2]:
            errors.append("luggage-service route contains a diagonal segment through the lobby")
    return errors, recipes, fragments


def build_assets(gen, fragments, selected):
    import sys
    sys.path.insert(0, str(ROOT / "sand3d"))
    sys.path.insert(0, str(ROOT / "tools"))
    bac = load("c12_020_024_build_and_check", ROOT / "sand3d/build_and_check.py")
    gate = load("c12_020_024_c12_gate", ROOT / "sand3d/c12_gate.py")
    entries = [dict(entry, delivery=delivery) for delivery, items in fragments.items()
               if delivery in selected for entry in items]
    pieces = [{"id": e["id"], "out": e["out"], "dims": tuple(e["dims_mm"]),
               "joints": e["joints"], "family": e["family"],
               "tri_budget": e.get("tri_budget"), "doorframe": e.get("doorframe", False),
               "mass_kg": e.get("mass_kg"), "socketType": e.get("socketType")} for e in entries]
    manifest, failures = [], 0
    for piece in pieces:
        failures += bac.check_piece(piece, manifest, failures)
    verdicts, returncode, expected = bac.validate(bac.OUT, names=[p["out"] for p in pieces])
    verdicts_by_name = {Path(filename).name: verdict for filename, verdict in verdicts.items()}
    for result in manifest:
        verdict = verdicts_by_name.get(result["file"])
        result["khronos"] = verdict or "MISSING"
        if verdict != "VALID":
            result["ok"] = False
            failures += 1
    c12_results = {}
    for entry in entries:
        if entry["family"] == "metric_prop":
            continue
        ok, lines = gate.gate(entry, write_receipt=False)
        c12_results[entry["id"]] = {"ok": ok, "lines": lines}
        failures += not ok
    for delivery in selected:
        delivery_entries = [e for e in entries if e["delivery"] == delivery]
        ids = {e["id"] for e in delivery_entries}
        report = {
            "workOrder": {"urban-roofs": "WO-C12-020", "skyscraper-structure": "WO-C12-021",
                          "skyscraper-interiors": "WO-C12-022", "chain-hotel-shell": "WO-C12-023",
                          "hotel-guest-floors": "WO-C12-024"}[delivery],
            "sharedQueueModified": False, "sharedManifestModified": False,
            "pieces": [m for m in manifest if m["program"].endswith(tuple(f"{i}.py" for i in ids))],
            "c12": {i: result for i, result in c12_results.items() if i in ids},
        }
        report["ok"] = all(p["ok"] for p in report["pieces"]) and all(c["ok"] for c in report["c12"].values())
        out = ROOT / "delivery" / delivery
        out.mkdir(parents=True, exist_ok=True)
        (out / "validation.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
        lines = ["Focused isolated build from queue.fragment.json",
                 "Command: .venv-sand3d/bin/python sand3d/recipes/validate_c12_020_024.py --build",
                 f"Pieces: {len(report['pieces'])}; C12-gated: {len(report['c12'])}",
                 f"Result: {'PASS' if report['ok'] else 'FAIL'}",
                 "Central assembly/render/runtime gates remain separate."]
        (out / "receipt.txt").write_text("\n".join(lines) + "\n")
    print(f"Isolated build: {len(manifest)} pieces, validator expected {expected}, rc {returncode}, failures {failures}")
    return failures or returncode


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--build", action="store_true")
    parser.add_argument("--orders", default="urban-roofs,skyscraper-structure,skyscraper-interiors,chain-hotel-shell,hotel-guest-floors")
    args = parser.parse_args()
    gen = load("c12_020_024_generator", GENERATOR)
    errors, _, fragments = validate_recipes(gen)
    for error in errors:
        print(f"ERROR: {error}")
    print(f"Recipe/fragment validation: {'PASS' if not errors else 'FAIL'} ({sum(len(v) for v in fragments.values())} assets)")
    if errors:
        return 1
    if args.build:
        selected = set(args.orders.split(","))
        unknown = selected - set(fragments)
        if unknown:
            print(f"Unknown delivery orders: {sorted(unknown)}")
            return 2
        return build_assets(gen, fragments, selected)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
