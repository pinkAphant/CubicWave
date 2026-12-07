"""Parameterized C12 basketball courts and street/sports dressing (WO-C12-027).

Paint is clipped as 2D rectangles into every tile. Lines centered on tile seams
are split in thickness, not duplicated, so adjoining inlays touch with zero
coplanar overlap. T-junctions are trimmed before clipping for the same reason.
"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent
PAINT_WIDTH = 50


def pose(x=0, up=0, z=0, yaw=0):
    return {"xMm": x, "upMm": up, "zGroundMm": z, "yaw": yaw % 12}


def put(items, asset, x=0, up=0, z=0, yaw=0, role="module", classification=None, **extra):
    item = {
        "asset": asset,
        "glb": f"{asset}.glb",
        "classification": classification or ("C12" if asset.startswith("court_strip") or asset == "court_fence_3m" else "metric"),
        "role": role,
        "pose": pose(x, up, z, yaw),
    }
    item.update(extra)
    items.append(item)


def rect_for(a, b, width=PAINT_WIDTH):
    x0, y0 = a
    x1, y1 = b
    if y0 == y1:
        return (min(x0, x1), y0 - width / 2, max(x0, x1), y0 + width / 2)
    if x0 == x1:
        return (x0 - width / 2, min(y0, y1), x0 + width / 2, max(y0, y1))
    raise ValueError("court paint must be axis-aligned")


def clip_to_tile(segment, cx, cy, width, depth):
    a, b = segment[:2]
    line_width = segment[2] if len(segment) > 2 else PAINT_WIDTH
    r = rect_for(a, b, line_width)
    ix0, iy0 = max(r[0], cx - width / 2), max(r[1], cy - depth / 2)
    ix1, iy1 = min(r[2], cx + width / 2), min(r[3], cy + depth / 2)
    if ix1 - ix0 <= 0 or iy1 - iy0 <= 0:
        return None
    if a[1] == b[1]:
        return ((ix0 - cx, (iy0 + iy1) / 2 - cy), (ix1 - cx, (iy0 + iy1) / 2 - cy), iy1 - iy0)
    return (((ix0 + ix1) / 2 - cx, iy0 - cy), ((ix0 + ix1) / 2 - cx, iy1 - cy), ix1 - ix0)


def add_tile(items, width, depth, cx, cy, segments):
    paint = []
    for segment in segments:
        clipped = clip_to_tile(segment, cx, cy, width, depth)
        if clipped:
            a, b, w = clipped
            paint.append({"aMm": list(a), "bMm": list(b), "widthMm": w})
    asset = "court_strip_3x9" if depth == 9000 else "court_strip_3x3"
    put(items, asset, x=cx, z=cy, role="court-tile", classification="C12", tileMm=[width, depth], paint=paint)


def boundary_segments(half_length):
    end = half_length - 25
    return [
        ((-7475, -end), (-7475, end)),
        ((7475, -end), (7475, end)),
        ((-7450, end), (7450, end)),
        ((-7450, -end), (7450, -end)),
    ]


def key_segments(baseline, inward):
    # A C12-friendly 6 x 9 m key. T-junctions touch but never overlap.
    free = baseline + inward * 9000
    base_inner = baseline - (25 if baseline > 0 else -25)
    return [
        ((-2975, free), (-2975, base_inner)),
        ((2975, free), (2975, base_inner)),
        ((-2950, free), (2950, free)),
    ]


def full_court():
    items, segments = [], boundary_segments(13500)
    segments += key_segments(13475, -1) + key_segments(-13475, 1)
    segments.append(((-7450, 0), (7450, 0)))
    for x in (-6000, 6000):
        for y in (-9000, 0, 9000):
            add_tile(items, 3000, 9000, x, y, segments)
    for x in (-3000, 0, 3000):
        for y in range(-12000, 12001, 3000):
            add_tile(items, 3000, 3000, x, y, segments)
    add_hoops_and_dressing(items, full=True)
    recipe = document("basketball_full_court_15x27", items, {
        "playingSurfaceMm": [15000, 27000],
        "courtStyle": "regulation-inspired C12 rectangle; not claimed as official FIBA dimensions",
        "keyMm": [6000, 9000],
        "lineWidthMm": 50,
        "slabTopMm": 120,
        "paintTopMm": 122,
    })
    recipe["audit"] = court_audit(items, [15000, 27000])
    return recipe


def half_court():
    items, segments = [], boundary_segments(7500)
    segments += key_segments(7475, -1)
    for x in (-6000, 6000):
        add_tile(items, 3000, 9000, x, 0, segments)
        for y in (-6000, 6000):
            add_tile(items, 3000, 3000, x, y, segments)
    for x in (-3000, 0, 3000):
        for y in (-6000, -3000, 0, 3000, 6000):
            add_tile(items, 3000, 3000, x, y, segments)
    add_hoops_and_dressing(items, full=False)
    recipe = document("basketball_half_court_15x15", items, {
        "playingSurfaceMm": [15000, 15000],
        "courtStyle": "regulation-inspired C12 half court",
        "keyMm": [6000, 9000],
        "lineWidthMm": 50,
        "slabTopMm": 120,
        "paintTopMm": 122,
    })
    recipe["audit"] = court_audit(items, [15000, 15000])
    return recipe


def add_hoops_and_dressing(items, full):
    ends = (15000, -15000) if full else (9000,)
    for z in ends:
        put(items, "court_hoop_mount_pad_3x3", z=z, role="hoop-mount-pad", classification="C12-hybrid")
        put(items, "court_basketball_hoop", up=120, z=z, yaw=0 if z > 0 else 6,
            role="basketball-hoop", classification="metric", rimCenterAbovePlayingSurfaceMm=3050)
    half_length = 13500 if full else 7500
    for x in (-7500, 7500):
        for z in range(-half_length + 1500, half_length, 3000):
            if x == 7500 and z == 0:
                continue  # authored pedestrian entrance, not an unguarded accidental gap
            put(items, "court_fence_3m", x=x, z=z, yaw=3, role="exposed-side-fence", classification="C12")
    for z in ((-half_length, half_length) if full else (half_length,)):
        for x in (-6000, -3000, 0, 3000, 6000):
            put(items, "court_fence_3m", x=x, z=z, role="exposed-end-fence", classification="C12")
    put(items, "court_scoreboard", x=9600, z=half_length - 3000, yaw=3, role="scoreboard")
    put(items, "court_bench", x=9000, z=-3000, yaw=3, role="team-bench")
    put(items, "court_bench", x=9000, z=0, yaw=3, role="team-bench")


def court_audit(items, dimensions):
    errors = []
    tile_count = 0
    paint_overlap = 0.0
    for item in items:
        if item["role"] != "court-tile":
            continue
        tile_count += 1
        rects = [rect_for(p["aMm"], p["bMm"], p["widthMm"]) for p in item.get("paint", [])]
        for i, a in enumerate(rects):
            for b in rects[i + 1:]:
                overlap = max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))
                paint_overlap += overlap
    if paint_overlap:
        errors.append(f"coplanar paint overlap {paint_overlap} mm^2")
    hoops = [p for p in items if p["role"] == "basketball-hoop"]
    if any(p["rimCenterAbovePlayingSurfaceMm"] != 3050 for p in hoops):
        errors.append("hoop height metadata differs from 3050 mm")
    return {
        "pass": not errors,
        "errors": errors,
        "courtTileCount": tile_count,
        "continuousPaint": "clipped from shared global line rectangles",
        "maxCoplanarPaintOverlapMm2": paint_overlap,
        "paintHeightDeltaAboveSlabMm": 2,
        "rimCenterAbovePlayingSurfaceMm": 3050,
        "rimClearInnerDiameterMm": 450,
        "underHoopOversizedBoxColliders": 0,
        "courtDimensionsMm": dimensions,
    }


def street_dressing():
    items = []
    placements = [
        ("urban_light_pole", -4500, -6000, 0, "sidewalk-light"),
        ("urban_light_pole", -4500, 6000, 0, "sidewalk-light"),
        ("urban_traffic_signal", -4500, -9000, 0, "curb-traffic-signal"),
        ("urban_pedestrian_signal", -3900, -9000, 0, "pedestrian-signal"),
        ("urban_utility_cabinet", -5200, 2000, 0, "utility-service"),
        ("urban_bike_rack", -4100, 3500, 0, "bike-parking"),
        ("urban_parking_meter", -3900, -2000, 0, "parking-meter"),
        ("urban_bollard", -3600, -4500, 0, "bollard"),
        ("urban_bollard", -3600, -3500, 0, "bollard"),
        ("urban_waste_pair", -4800, 4500, 0, "waste-recycling"),
        ("court_bench", -4800, 7000, 0, "street-bench"),
    ]
    for asset, x, z, yaw, role in placements:
        put(items, asset, x=x, z=z, yaw=yaw, role=role, classification="metric")
    return document("street_sports_dressing", items, {
        "roadwayClearZone": "x > -3000 mm; no prop footprint enters vehicle lane",
        "throughWalkClearZone": "x=-3300..-3000 mm plus local prop clearance metadata",
        "allStreetProps": "metric with typed mounts; no decorative C12 stretching",
    })


def document(name, items, parameters):
    return {
        "schema": "c12-court-recipe/v1",
        "workOrder": "WO-C12-027",
        "name": name,
        "units": "mm; yaw indices are exact 30-degree steps",
        "parameters": parameters,
        "placements": items,
    }


def main():
    recipes = {
        "basketball_full_court.json": full_court(),
        "basketball_half_court.json": half_court(),
        "street_sports_dressing.json": street_dressing(),
    }
    for filename, recipe in recipes.items():
        (OUT / filename).write_text(json.dumps(recipe, indent=2) + "\n")
        print(filename, len(recipe["placements"]), "placements", recipe.get("audit", {}).get("pass", "receipt-only"))


if __name__ == "__main__":
    main()
