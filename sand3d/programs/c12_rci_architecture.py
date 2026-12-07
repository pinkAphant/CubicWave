"""Reusable architectural solids for the C12 RCI shape grammar.

Walls are built as jambs, sills, and lintels rather than textured slabs. Door leaves
have real revolute/prismatic joints. Upper floors are decomposed around authored
stair openings, so no hidden solid slab caps a landing.
"""
from __future__ import annotations

import copy
import math

import sand3d as s3d

MATERIALS = {
    "residential": {
        "wall": ("pine", "#d8c39a"), "trim": ("plastic", "#f1eadc"),
        "floor": ("concrete", "#8c867b"), "roof": ("painted_metal", "#68443b"),
        "door": ("pine", "#745037"), "glass": ("glass", "#8bc4d8"),
    },
    "commercial": {
        "wall": ("ceramic", "#d9d5ca"), "trim": ("painted_metal", "#324652"),
        "floor": ("concrete", "#99958d"), "roof": ("painted_metal", "#33404a"),
        "door": ("painted_metal", "#496773"), "glass": ("glass", "#70b8ca"),
    },
    "industrial": {
        "wall": ("steel", "#858d91"), "trim": ("painted_metal", "#d2aa38"),
        "floor": ("concrete", "#777b7d"), "roof": ("painted_metal", "#41494d"),
        "door": ("painted_metal", "#59656a"), "glass": ("glass", "#83aeb7"),
    },
}


def _material(obj, material, **kwargs):
    return s3d.material(obj, material[0], color=material[1], **kwargs)


def _box(name, width, depth, height, x, z, material, y=0):
    return _material(s3d.at(s3d.box(name, width, depth, height), x=x, y=y, z=z), material)


def _leaf(opening, namespace, jamb, materials):
    oid = opening["id"]
    width, height = opening["width_mm"], opening["height_mm"]
    u = opening["u_mm"]
    if opening["kind"] == "rollup":
        plate = _box(f"{oid}_leaf", width - 30, 35, height - 20, u, 0, materials["door"])
        ribs = []
        for i in range(1, 8):
            ribs.append(_box(f"{oid}_slat_{i}", width - 30, 18, 45, u,
                             i * (height - 100) / 8, materials["trim"], y=-25))
        leaf = s3d.group(f"{oid}_leaf_group", plate, *ribs)
        s3d.joint(f"{namespace}_{oid}_raise", leaf, on=s3d.bbox(jamb, "+X-Z"),
                  kind="prismatic", axis="Z", range=(0, height))
        return leaf

    leaf_w, leaf_h = width - 40, height - 20
    leaf = _box(f"{oid}_leaf", leaf_w, 42, leaf_h, 0, 0, materials["door"])
    handle = _box(f"{oid}_handle", 45, 30, 45, leaf_w / 2 - 130, 1030,
                  materials["trim"], y=-35)
    leaf = s3d.group(f"{oid}_leaf_group", leaf, handle)
    s3d.at(leaf, x=u + 20, z=0)
    s3d.joint(f"{namespace}_{oid}_hinge", leaf, on=s3d.bbox(jamb, "+X-Z"),
              kind="revolute", axis="Z", range=(0, 95))
    return leaf


def _window(opening, materials):
    u = opening["u_mm"]
    sill, width, height = opening["sill_mm"], opening["width_mm"], opening["height_mm"]
    oid = opening["id"]
    glass = _box(f"{oid}_glass", width - 70, 12, height - 70, u, sill + 35,
                 materials["glass"])
    # Glass remains a real thin solid inside a genuinely empty wall aperture.
    glass = s3d.material(glass, materials["glass"][0], color=materials["glass"][1], opacity=0.38)
    frame_w = 45
    parts = [glass]
    for x in (u - width / 2 + frame_w / 2, u + width / 2 - frame_w / 2):
        parts.append(_box(f"{oid}_jamb", frame_w, 55, height, x, sill, materials["trim"]))
    for z in (sill, sill + height - frame_w):
        parts.append(_box(f"{oid}_rail", width - 2 * frame_w, 55, frame_w, u, z,
                          materials["trim"]))
    return parts


def build_wall(wall, height, base_z, zone, namespace, floor=0):
    """Build one local wall along X, exterior toward -Y, base at local Z=0."""
    materials = MATERIALS[zone]
    openings = sorted([o for o in wall["openings"]
                       if o.get("floors") == "all" or floor in o.get("floors", [0])],
                      key=lambda o: o["u_mm"])
    length, thickness = wall["length_mm"], wall["thickness_mm"]
    parts = []
    cursor = -length / 2
    for index, opening in enumerate(openings):
        left = opening["u_mm"] - opening["width_mm"] / 2
        right = opening["u_mm"] + opening["width_mm"] / 2
        if left < cursor - 1e-6 or right > length / 2 + 1e-6:
            raise ValueError(f"{wall['id']}: overlapping or out-of-wall opening {opening['id']}")
        jamb = None
        if left > cursor:
            jamb = _box(f"{wall['id']}_jamb_{index}", left - cursor, thickness, height,
                        (left + cursor) / 2, 0, materials["wall"])
            parts.append(jamb)
        sill = opening.get("sill_mm", 0)
        top = sill + opening["height_mm"]
        if sill > 0:
            parts.append(_box(f"{opening['id']}_sill_wall", opening["width_mm"], thickness,
                              sill, opening["u_mm"], 0, materials["wall"]))
        if top < height:
            parts.append(_box(f"{opening['id']}_lintel", opening["width_mm"], thickness,
                              height - top, opening["u_mm"], top, materials["wall"]))
        if opening["kind"] in ("door", "rollup"):
            if jamb is None:
                raise ValueError(f"{opening['id']}: hinged opening needs a left jamb")
            parts.append(_leaf(opening, namespace, jamb, materials))
        elif opening["kind"] == "window":
            parts.extend(_window(opening, materials))
        cursor = right
    if cursor < length / 2:
        parts.append(_box(f"{wall['id']}_end", length / 2 - cursor, thickness, height,
                          (length / 2 + cursor) / 2, 0, materials["wall"]))
    door_tags = [o["id"] for o in openings if o["kind"] in ("door", "rollup")]
    suffix = "_" + "_".join(door_tags) if door_tags else ""
    wall_group = s3d.group(f"{wall['id']}_floor{floor}{suffix}", *parts)
    return s3d.at(wall_group, z=base_z)


def build_floor(name, width, depth, thickness, base_z, openings, material):
    """Axis-aligned exact floor decomposition; every opening is a real void."""
    rects = [o["rect_mm"] for o in openings]
    xs = {-width / 2, width / 2}
    ys = {-depth / 2, depth / 2}
    for rect in rects:
        xs.update((max(-width / 2, rect[0]), min(width / 2, rect[2])))
        ys.update((max(-depth / 2, rect[1]), min(depth / 2, rect[3])))
    xs, ys = sorted(xs), sorted(ys)
    parts = []
    for ix, (x0, x1) in enumerate(zip(xs, xs[1:])):
        for iy, (y0, y1) in enumerate(zip(ys, ys[1:])):
            if x1 - x0 < 0.01 or y1 - y0 < 0.01:
                continue
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            if any(r[0] < cx < r[2] and r[1] < cy < r[3] for r in rects):
                continue
            parts.append(_box(f"{name}_tile_{ix}_{iy}", x1 - x0, y1 - y0, thickness,
                              cx, base_z, material, y=cy))
    return s3d.group(name, *parts)


def build_stairs(stair, storey_height, material):
    """Solid tread boxes with exact rise/going and an open upper landing."""
    parts = []
    x, y = stair["start_mm"]
    direction = stair["direction"]
    width, going = stair["width_mm"], stair["going_mm"]
    base = stair["base_z_mm"]
    for k in range(1, stair["risers"] + 1):
        height = k * stair["rise_mm"]
        travel = (k - 0.5) * going
        if direction == "y+":
            cx, cy, w, d = x, y + travel, width, going
        elif direction == "y-":
            cx, cy, w, d = x, y - travel, width, going
        elif direction == "x+":
            cx, cy, w, d = x + travel, y, going, width
        else:
            cx, cy, w, d = x - travel, y, going, width
        parts.append(_box(f"{stair['id']}_tread_{k:02d}", w, d, height,
                          cx, base, material, y=cy))
    # A thin exact landing plate at the upper datum, outside the last going.
    landing = stair["landing_rect_mm"]
    lw, ld = landing[2] - landing[0], landing[3] - landing[1]
    parts.append(_box(f"{stair['id']}_landing", lw, ld, 100,
                      (landing[0] + landing[2]) / 2, base + storey_height - 100,
                      material, y=(landing[1] + landing[3]) / 2))
    return s3d.group(stair["id"], *parts)


def build_roof(recipe, zone):
    """Flat parapet or faceted gable, seated exactly on the roof interface."""
    materials = MATERIALS[zone]
    w, d = recipe["size_mm"]
    z = recipe["roof_interface"]["z_mm"]
    roof = recipe["roof"]
    if roof["kind"] == "gable":
        # wedge's ridge is rotated onto global X; W/D swap before the quarter turn.
        obj = _material(s3d.wedge("gable_roof", d, w, roof["rise_mm"], top=0), materials["roof"])
        s3d.at(obj, rz=90, z=z)
        return obj
    parts = [_box("roof_deck", w, d, 200, 0, z, materials["roof"])]
    parapet = roof.get("parapet_mm", 400)
    t = 150
    for y in (-d / 2 + t / 2, d / 2 - t / 2):
        parts.append(_box("roof_parapet_x", w, t, parapet, 0, z + 200,
                          materials["wall"], y=y))
    for x in (-w / 2 + t / 2, w / 2 - t / 2):
        parts.append(_box("roof_parapet_y", t, d - 2 * t, parapet, x, z + 200,
                          materials["wall"]))
    return s3d.group("flat_roof", *parts)
