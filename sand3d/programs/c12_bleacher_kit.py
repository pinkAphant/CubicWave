"""Shared exact C12 bleacher geometry (WO-C12-016).

Authored in Sand3D millimetres: X across a bay, Y radially/rearward, Z up.
Three 1000 mm tiers rise 450 mm each. Aisles insert a 225 mm half-step, so
their 500 mm treads meet every seating tier at exactly the same elevation.
The wedge builders use analytic +/-15 degree radial edges; twelve copies close
without a residual angle or an edited vertex.
"""
import math

import sand3d as s3d

BAY = 3000
ROW_DEPTH = 1000
ROWS = 3
RISE = 450
AISLE_RISE = 225
TREAD = 120
SEAT_RISE = 450
RAIL_H = 1100
SQRT3 = math.sqrt(3.0)
SIN15 = (SQRT3 - 1.0) / (2.0 * math.sqrt(2.0))
COS15 = (SQRT3 + 1.0) / (2.0 * math.sqrt(2.0))
# Use the trigonometric values, not rounded coordinates, for closed wedge seams.
SIN15 = math.sin(math.radians(15.0))
COS15 = math.cos(math.radians(15.0))

CONCRETE = ("concrete", "#b8b9b2")
STEEL = ("steel", "#46545c")
BENCH = ("painted_metal", "#147d92")
SEAT = ("painted_metal", "#e28a24")
AISLE = ("concrete", "#d7d2bd")
ACCESS = ("painted_metal", "#2f8f83")
RAIL = ("steel", "#d5d9d6")


def meta(classification="C12", **extra):
    scene = {
        "workOrder": "WO-C12-016",
        "classification": classification,
        "units": "mm-authored / m-exported",
        "tierDepthMm": ROW_DEPTH,
        "tierRiseMm": RISE,
        "aisleRiseMm": AISLE_RISE,
    }
    scene.update(extra)
    return {"scene_extras": scene}


def box_at(name, w, d, h, x=0, y=0, z=0, rz=0):
    ob = s3d.box(name, w, d, h)
    return s3d.at(ob, x=x, y=y, z=z, rz=rz, anchor="center") if rz else s3d.at(ob, x=x, y=y, z=z)


def material_group(name, objects, material):
    return s3d.material(s3d.group(name, *objects), *material)


def straight_frame():
    objects = []
    for x in (-1350, 1350):
        for row in range(ROWS):
            y = -1000 + row * ROW_DEPTH
            top = (row + 1) * RISE - TREAD
            objects.append(box_at(f"frame_post_{x}_{row}", 100, 100, top, x=x, y=y))
            objects.append(box_at(f"frame_foot_{x}_{row}", 260, 260, 30, x=x, y=y))
        objects.append(box_at(f"frame_side_beam_{x}", 100, 2800, 100, x=x, z=320))
    for row in range(ROWS):
        y = -1000 + row * ROW_DEPTH
        z = (row + 1) * RISE - TREAD - 80
        objects.append(box_at(f"frame_cross_beam_{row}", 2800, 100, 80, y=y, z=z))
    return material_group("support_frame", objects, STEEL)


def straight_treads(aisle=False):
    objects = []
    if aisle:
        for step in range(6):
            top = (step + 1) * AISLE_RISE
            y = -1250 + step * 500
            objects.append(box_at(f"aisle_tread_{step}", BAY, 500, TREAD, y=y, z=top - TREAD))
    else:
        for row in range(ROWS):
            top = (row + 1) * RISE
            y = -1000 + row * ROW_DEPTH
            objects.append(box_at(f"tier_tread_{row}", BAY, ROW_DEPTH, TREAD, y=y, z=top - TREAD))
    return material_group("aisle_treads" if aisle else "tier_treads", objects, AISLE if aisle else CONCRETE)


def straight_seats(variant):
    if variant == "aisle":
        return None
    objects = []
    for row in range(ROWS):
        tread = (row + 1) * RISE
        y = -1000 + row * ROW_DEPTH + 80
        if variant == "bench":
            objects.append(box_at(f"bench_slat_{row}", 2700, 340, 70, y=y, z=tread + 370))
            objects.append(box_at(f"bench_back_{row}", 2700, 60, 360, y=y + 150, z=tread + 420))
            for x in (-1050, 1050):
                objects.append(box_at(f"bench_leg_{row}_{x}", 70, 220, 370, x=x, y=y, z=tread))
        elif variant == "seat":
            for col, x in enumerate((-1080, -540, 0, 540, 1080)):
                objects.append(box_at(f"seat_pan_{row}_{col}", 430, 400, 70, x=x, y=y, z=tread + 380))
                objects.append(box_at(f"seat_back_{row}_{col}", 430, 60, 430, x=x, y=y + 170, z=tread + 420))
                objects.append(box_at(f"seat_pedestal_{row}_{col}", 80, 180, 380, x=x, y=y, z=tread))
        else:
            raise ValueError(f"unknown straight seating variant: {variant}")
    return material_group(f"{variant}_rows", objects, BENCH if variant == "bench" else SEAT)


def build_straight(variant="bench", name=None):
    parts = [straight_frame(), straight_treads(aisle=variant == "aisle")]
    seats = straight_seats(variant)
    if seats is not None:
        parts.append(seats)
    return s3d.assembly(name or f"c12_bleacher_{variant}_3x3", *parts)


def sector_points(r_inner, r_outer, center_radius=0):
    """Annular trapezoid on exact C12 rays 0 and 30 degrees.

    The circle center is the local origin. center_radius remains in the API for
    recipe readability, but deliberately does not translate onto the 15-degree
    bisector (which would introduce sqrt(2) and leave the C12 lattice).
    """
    return [
        (0, r_inner),
        (-r_inner / 2.0, r_inner * SQRT3 / 2.0),
        (-r_outer / 2.0, r_outer * SQRT3 / 2.0),
        (0, r_outer),
    ]


def sector_prism(name, r_inner, r_outer, center_radius, bottom, height):
    return s3d.at(
        s3d.extrude(name, s3d.poly(sector_points(r_inner, r_outer, center_radius)), height),
        z=bottom,
    )


def wedge_frame(r_inner, center_radius):
    objects = []
    for row in range(ROWS):
        r0 = r_inner + row * ROW_DEPTH
        r1 = r0 + ROW_DEPTH
        r = (r0 + r1) / 2.0
        top = (row + 1) * RISE - TREAD
        # Grounded posts sit on the two exact radial edges, not the sqrt(2) bisector.
        for side, (x, y) in enumerate(((0, r), (-r / 2.0, r * SQRT3 / 2.0))):
            objects.append(box_at(f"wedge_post_{row}_{side}", 90, 90, top, x=x, y=y))
            objects.append(box_at(f"wedge_foot_{row}_{side}", 240, 240, 30, x=x, y=y))
        objects.append(sector_prism(
            f"wedge_cross_beam_{row}", r - 45, r + 45, center_radius, top - 90, 90,
        ))
    return material_group("wedge_support_frame", objects, STEEL)


def wedge_treads(r_inner, center_radius, aisle=False):
    objects = []
    count = 6 if aisle else ROWS
    radial = 500 if aisle else ROW_DEPTH
    for index in range(count):
        top = (index + 1) * (AISLE_RISE if aisle else RISE)
        objects.append(sector_prism(
            f"wedge_{'aisle' if aisle else 'tier'}_tread_{index}",
            r_inner + index * radial,
            r_inner + (index + 1) * radial,
            center_radius,
            top - TREAD,
            TREAD,
        ))
    return material_group("wedge_aisle_treads" if aisle else "wedge_tier_treads", objects, AISLE if aisle else CONCRETE)


def wedge_seats(r_inner, center_radius, variant):
    if variant == "aisle":
        return None
    if variant not in ("bench", "seat"):
        raise ValueError(f"unknown wedge seating variant: {variant}")
    objects = []
    for row in range(ROWS):
        r = r_inner + row * ROW_DEPTH + 540
        tread = (row + 1) * RISE
        # Annular-trapezoid benches need no non-C12 15-degree node rotation.
        objects.append(sector_prism(
            f"wedge_bench_{row}", r - 160, r + 160, center_radius, tread + 370, 70,
        ))
        objects.append(sector_prism(
            f"wedge_bench_back_{row}", r + 110, r + 170, center_radius, tread + 420, 340,
        ))
    return material_group("wedge_bench_rows", objects, BENCH if variant == "bench" else SEAT)


def build_wedge(r_inner=3000, variant="bench", name=None):
    center_radius = r_inner + 1500
    parts = [wedge_frame(r_inner, center_radius), wedge_treads(r_inner, center_radius, variant == "aisle")]
    seats = wedge_seats(r_inner, center_radius, variant)
    if seats is not None:
        parts.append(seats)
    label = name or f"c12_bleacher_wedge_{'inner' if r_inner == 3000 else 'outer'}_{variant}_30"
    return s3d.assembly(label, *parts)


def build_accessible_deck():
    frame = []
    for x in (-1350, 1350):
        for y in (-1350, 1350):
            frame.append(box_at(f"accessible_post_{x}_{y}", 100, 100, RISE - TREAD, x=x, y=y))
            frame.append(box_at(f"accessible_foot_{x}_{y}", 260, 260, 30, x=x, y=y))
    parts = [material_group("accessible_support_frame", frame, STEEL)]
    deck = box_at("accessible_deck", BAY, BAY, TREAD, z=RISE - TREAD)
    parts.append(s3d.material(deck, *CONCRETE))
    # Flush inlaid turning-space marker, explicitly non-colliding.
    marker = s3d.material(box_at("accessible_turning_marker", 1500, 1500, 2, z=RISE), *ACCESS)
    parts.append(marker)
    return s3d.assembly("c12_bleacher_accessible_deck_3x3", *parts)


def build_triangle_infill():
    h = 1500 * SQRT3
    points = [(-1500, -h / 2), (1500, -h / 2), (0, h / 2)]
    deck = s3d.extrude("triangle_infill_deck", s3d.poly(points), RISE)
    return s3d.assembly("c12_bleacher_triangle_infill_3m", s3d.material(deck, *CONCRETE))


def rail_objects(length, stepped=False):
    objects = []
    if stepped:
        for row in range(ROWS):
            y = -1000 + row * ROW_DEPTH
            z = (row + 1) * RISE + RAIL_H - 70
            objects.append(box_at(f"side_top_rail_{row}", 60, ROW_DEPTH, 70, y=y, z=z))
            objects.append(box_at(f"side_mid_rail_{row}", 45, ROW_DEPTH, 45, y=y, z=z - 500))
        for i, y in enumerate((-1450, -500, 500, 1450)):
            row = min(2, i if i < 3 else 2)
            h = (row + 1) * RISE + RAIL_H
            objects.append(box_at(f"side_post_{i}", 70, 70, h, y=y))
    else:
        objects.append(box_at("guard_top_rail", length, 70, 70, z=RAIL_H - 70))
        objects.append(box_at("guard_mid_rail", length, 45, 45, z=500))
        for i, x in enumerate((-length / 2 + 45, length / 2 - 45)):
            objects.append(box_at(f"guard_post_{i}", 80, 80, RAIL_H, x=x))
    return objects


def build_rail(name="c12_bleacher_rail_3m", length=3000, stepped=False):
    return s3d.assembly(name, material_group("exposed_edge_guardrail", rail_objects(length, stepped), RAIL))


def build_sector_rail(radius, center_radius, name):
    objects = [
        sector_prism("sector_guard_top", radius - 35, radius + 35, center_radius, RAIL_H - 70, 70),
        sector_prism("sector_guard_mid", radius - 22.5, radius + 22.5, center_radius, 500, 45),
    ]
    for side, (x, y) in enumerate(((0, radius), (-radius / 2.0, radius * SQRT3 / 2.0))):
        objects.append(box_at(f"sector_guard_post_{side}", 80, 80, RAIL_H, x=x, y=y))
    return s3d.assembly(name, material_group("exposed_sector_guardrail", objects, RAIL))
