"""Geometry-level aperture and curtain audit for WO-C12-020..024.

Reads only the shipped GLBs. Door checks ignore moving leaves and intersect the
authored clear prism with world-space static implicit-box colliders. Curtain
checks evaluate the exported joint limits and actual vertices at open, half and
closed positions. This is not a runtime traversal or animated sweep test.
"""
from pathlib import Path
import math
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "sand3d"))
sys.path.insert(0, str(ROOT / "tools"))

import build_and_check as bac  # noqa: E402
from verify_kit import read_glb  # noqa: E402

OUT = ROOT / "out_sand3d"
FAILURES = []
CHECKS = 0


def load_asset(asset):
    doc, blob, errors = read_glb(OUT / f"{asset}.glb")
    if errors:
        raise ValueError(f"{asset}: invalid GLB container: {errors}")
    return doc, blob


def close(actual, expected, label, tolerance=1e-5):
    global CHECKS
    CHECKS += 1
    if abs(actual - expected) > tolerance:
        FAILURES.append(f"{label}: got {actual}, expected {expected}")


def aperture(asset, label, lo, hi):
    """Check a clear prism in glTF metres: authored (x,y,z) -> (x,z,-y)."""
    global CHECKS
    CHECKS += 1
    doc, _ = load_asset(asset)
    blockers = []
    for name, alo, ahi in bac._static_box_aabbs(doc):
        if all(min(ahi[axis], hi[axis]) - max(alo[axis], lo[axis]) > 1e-7
               for axis in range(3)):
            blockers.append(name)
    if blockers:
        FAILURES.append(f"{asset}/{label}: static blockers {blockers}")
    else:
        print(f"APERTURE PASS {asset}/{label}")


def named_box(boxes, prefix):
    matches = [bounds for name, bounds in boxes.items() if name.startswith(prefix)]
    if len(matches) != 1:
        raise ValueError(f"expected one collider named {prefix}, got {len(matches)}")
    return matches[0]


def audit_room_windows():
    for asset in ("c12_hotel_room_standard_6x9", "c12_hotel_room_accessible_6x9",
                  "c12_hotel_room_adjoining_6x9"):
        doc, _ = load_asset(asset)
        boxes = {name: (lo, hi) for name, lo, hi in bac._static_box_aabbs(doc)}
        left_lo, left_hi = named_box(boxes, "room_rear_left")
        right_lo, right_hi = named_box(boxes, "room_rear_right")
        glass_lo, glass_hi = named_box(boxes, "room_window_glass")
        close(left_hi[0] + right_lo[0], 0.0, f"{asset} rear wall symmetry")
        close(right_lo[0] - left_hi[0], 3.0, f"{asset} window clear width")
        close(glass_hi[0] - glass_lo[0], 3.0, f"{asset} glass width")
        close(glass_hi[1] - glass_lo[1], 1.9, f"{asset} glass height")
        close(left_hi[0], -1.5, f"{asset} left window jamb")
        close(right_lo[0], 1.5, f"{asset} right window jamb")
        print(f"WINDOW PASS {asset}: 3000 x 1900 mm")


def mesh_points(doc, blob, worlds, index, offset=(0.0, 0.0, 0.0)):
    node = doc["nodes"][index]
    if "mesh" not in node:
        return []
    transform = worlds[index]
    points = []
    for primitive in doc["meshes"][node["mesh"]]["primitives"]:
        for point in bac.accessor_values(doc, blob, primitive["attributes"]["POSITION"]):
            world = [sum(transform[row][col] * point[col] for col in range(3)) + transform[row][3]
                     for row in range(3)]
            points.append(tuple(world[axis] + offset[axis] for axis in range(3)))
    return points


def audit_curtains():
    for kind in ("blackout", "sheer"):
        asset = f"c12_curtain_{kind}_3m"
        doc, blob = load_asset(asset)
        worlds = bac._node_worlds(doc)
        physics_joints = doc["extensions"]["KHR_physics_rigid_bodies"]["physicsJoints"]
        for side, sign in (("left", -1), ("right", 1)):
            name = f"curtain_{kind}_{side}"
            index = next(i for i, node in enumerate(doc["nodes"]) if node.get("name") == name)
            body = doc["nodes"][index]["extensions"]["KHR_physics_rigid_bodies"]
            joint = physics_joints[body["joint"]["joint"]]
            free = [(limit["linearAxes"][0], limit) for limit in joint["limits"]
                    if len(limit.get("linearAxes", [])) == 1
                    and (limit.get("min", 0) != 0 or limit.get("max", 0) != 0)]
            global CHECKS
            CHECKS += 1
            if len(free) != 1:
                FAILURES.append(f"{name}: expected one free prismatic axis, got {free}")
                continue
            axis, limit = free[0]
            expected_lo, expected_hi = (-1.35, 0.0) if sign < 0 else (0.0, 1.35)
            close(axis, 0, f"{name} joint axis")
            close(limit["min"], expected_lo, f"{name} minimum joint limit")
            close(limit["max"], expected_hi, f"{name} maximum joint limit")
            for state, fraction in (("closed", 0.0), ("half", 0.5), ("open", 1.0)):
                points = mesh_points(doc, blob, worlds, index, (sign * 1.35 * fraction, 0, 0))
                extreme = max(abs(point[0]) for point in points)
                close(extreme, 1.475 + 1.35 * fraction, f"{name} {state} stack extent")
                CHECKS += 1
                if extreme > 2.850001:
                    FAILURES.append(f"{name} {state}: stack leaves the +/-2850 mm bay")
        all_points = []
        for index in worlds:
            all_points.extend(mesh_points(doc, blob, worlds, index))
        # In the recipe the pack is 4300 mm from room centre. The inner face of
        # the 30 mm rear glass is at 4435 mm. Finials are the deepest geometry.
        deepest_mm = max(-point[2] for point in all_points) * 1000
        close(deepest_mm, 80.0, f"{asset} deepest geometry")
        close(4435.0 - (4300.0 + deepest_mm), 55.0, f"{asset} rear-glazing clearance")
        print(f"CURTAIN PASS {asset}: independent 1350 mm travel; open/half/closed inside bay; 55 mm glass clearance")


def audit_corridor():
    global CHECKS
    doc, blob = load_asset("c12_hotel_corridor_3x9")
    worlds = bac._node_worlds(doc)
    index = next(i for i, node in enumerate(doc["nodes"]) if node.get("name", "").startswith("corridor_runner"))
    points = mesh_points(doc, blob, worlds, index)
    lo, hi = min(point[1] for point in points), max(point[1] for point in points)
    close(lo, 0.0, "corridor runner base")
    close(hi, 0.02, "corridor runner thickness")
    close(0.180 + hi, 0.200, "recipe corridor walking surface")
    CHECKS += 1
    if any("collider" in (node.get("extensions", {}).get("KHR_physics_rigid_bodies", {}))
           for node in doc["nodes"]):
        FAILURES.append("finish-only corridor must not duplicate structural or luminaire colliders")
    print("CORRIDOR PASS: collider-free 20 mm finish at Z=180 meets rooms at Z=200 mm")


def main():
    for asset in ("c12_tower_service_door_3x3", "c12_tower_curtain_door_3x3",
                  "c12_hotel_service_door_3x3"):
        aperture(asset, "centered-service-door", (-0.5, 0.02, -0.15), (0.5, 2.2, 0.15))
    aperture("c12_hotel_entrance_auto_6x3", "automatic-lobby-opening",
             (-1.15, 0.02, -0.15), (1.15, 2.4, 0.15))
    aperture("c12_hotel_restroom_3x3", "restroom-door",
             (-0.45, 0.02, 1.30), (0.45, 2.1, 1.60))
    for asset in ("c12_tower_interior_restroom_3x3", "c12_tower_interior_utility_3x3"):
        aperture(asset, "partition-door", (-0.45, 0.02, 1.30), (0.45, 2.1, 1.60))
    for authored_y, label in ((-1500, "south"), (1500, "north")):
        aperture("c12_tower_interior_cellular_office_6x6", f"cell-{label}",
                 (-0.45, 0.02, -authored_y / 1000 - 0.15),
                 (0.45, 2.1, -authored_y / 1000 + 0.15))
    for asset, entry_width, bath_width in (
            ("c12_hotel_room_standard_6x9", 1000, 900),
            ("c12_hotel_room_accessible_6x9", 1200, 1200),
            ("c12_hotel_room_adjoining_6x9", 1000, 900)):
        aperture(asset, "room-entry",
                 ((-1800 - entry_width / 2) / 1000, 0.02, 4.30),
                 ((-1800 + entry_width / 2) / 1000, 2.2, 4.60))
        aperture(asset, "bathroom-entry",
                 ((1550 - bath_width / 2) / 1000, 0.02, 1.30),
                 ((1550 + bath_width / 2) / 1000, 2.1, 1.60))
    for x, side in ((-2.95, "left"), (2.95, "right")):
        aperture("c12_hotel_room_adjoining_6x9", f"adjoining-{side}",
                 (x - 0.15, 0.02, -0.45), (x + 0.15, 2.1, 0.45))
    aperture("c12_roof_urban_access_3x3", "side-door",
             (1.30, 3.02, -1.35), (1.60, 5.10, -0.45))
    aperture("c12_roof_urban_hatch_3x3", "roof-opening",
             (-0.55, -0.05, -0.65), (0.55, 0.25, 0.65))
    audit_room_windows()
    audit_corridor()
    audit_curtains()
    print(f"Focused geometry audit: {CHECKS} checks, {len(FAILURES)} failures")
    for failure in FAILURES:
        print(f"ERROR: {failure}")
    print("Scope: static aperture blockers and sampled curtain positions only; no animated door sweep or runtime traversal claim.")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    raise SystemExit(main())
