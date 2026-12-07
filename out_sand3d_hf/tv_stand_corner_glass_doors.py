"""Angled corner TV stand with twin framed glass doors 1100x620x620mm.

Front at -Y, clipped 45-deg rear corners for room-corner fit, floor z=0,
top z=620. Dark walnut-finish body (walnut #4C311E) as hollow shelled
carcass open at the front; four feet z=0..60; top open media slot
(z=450..590) and lower dual-shelf bay (mid-shelf z=255..273). Twin
walnut-framed smoked-glass doors hinge outward via joints glass_door_l
(axis -Z, 0..105) and glass_door_r (axis +Z, 0..105).
"""
import sand3d as s3d

WALNUT = ("walnut", "#4C311E")
GLASS = ("glass", "#2B333A")
BRASS = ("brass", "#C99B3C")

HW, HD, CLIP = 550, 310, 130
PLAN = [(-HW, -HD), (HW, -HD), (HW, HD - CLIP), (HW - CLIP, HD),
        (-HW + CLIP, HD), (-HW, HD - CLIP)]
# shelf plans inset 15mm so edges embed into the 20mm shell walls
SHELF_PLAN = [(-535, -290), (535, -290), (535, 170), (410, 295),
              (-410, 295), (-535, 170)]


def _door_frame(name, knob_x):
    """Walnut-framed smoked-glass door ~470x360x18 with brass knob."""
    rail_l = s3d.material(
        s3d.at(s3d.box(name + "_rail_l", 20, 22, 360), x=-225, z=0), *WALNUT)
    rail_r = s3d.material(
        s3d.at(s3d.box(name + "_rail_r", 20, 22, 360), x=225, z=0), *WALNUT)
    rail_b = s3d.material(
        s3d.at(s3d.box(name + "_rail_b", 410, 18, 20), z=0), *WALNUT)
    rail_t = s3d.material(
        s3d.at(s3d.box(name + "_rail_t", 410, 18, 20), z=340), *WALNUT)
    pane = s3d.material(
        s3d.at(s3d.box(name + "_glass_pane", 436, 10, 320), z=20), *GLASS)
    knob = s3d.material(
        s3d.at(s3d.cylinder(name + "_knob", 24, 40), x=knob_x, y=2, z=180),
        *BRASS)
    return s3d.group(name, rail_l, rail_r, rail_b, rail_t, pane, knob)


def build():
    parts = []
    # four feet z=0..60 under the carcass
    for i, (fx, fy) in enumerate(((-430, -220), (430, -220),
                                  (-380, 200), (380, 200))):
        parts.append(s3d.material(
            s3d.at(s3d.box("foot_%d" % i, 80, 80, 60), x=fx, y=fy, z=0),
            *WALNUT))
    # hollow carcass: extruded clipped plan, shelled 20mm, open front (-Y)
    body = s3d.at(s3d.extrude("corner_body", s3d.poly(PLAN, chamfer=8), 560),
                  z=60)
    body = s3d.shell(body, 20, open="-Y")
    parts.append(s3d.material(body, *WALNUT))
    # mid shelf z=255..270 and media slot floor z=435..450 (edges embedded)
    parts.append(s3d.material(
        s3d.at(s3d.extrude("mid_shelf", s3d.poly(SHELF_PLAN), 15), z=255),
        *WALNUT))
    parts.append(s3d.material(
        s3d.at(s3d.extrude("slot_floor", s3d.poly(SHELF_PLAN), 15), z=435),
        *WALNUT))
    # front frame rails (1080 wide, inset from body sides), proud of front
    parts.append(s3d.material(
        s3d.at(s3d.box("front_top_rail", 1080, 30, 40), y=-292, z=576),
        *WALNUT))
    parts.append(s3d.material(
        s3d.at(s3d.box("front_mid_rail", 1080, 30, 25), y=-292, z=445),
        *WALNUT))
    parts.append(s3d.material(
        s3d.at(s3d.box("center_stile", 40, 30, 367), y=-292, z=85),
        *WALNUT))
    # twin glass doors in the lower bay (closed pose), recessed off the
    # front rim plane to avoid coplanar faces
    door_l = s3d.at(_door_frame("glass_door_l", 195), x=-262, y=-295, z=80)
    s3d.joint("glass_door_l", door_l, on=s3d.bbox(parts[1], "-X-Z"),
              kind="revolute", axis="-Z", range=(0, 105))
    door_r = s3d.at(_door_frame("glass_door_r", -195), x=262, y=-295, z=80)
    s3d.joint("glass_door_r", door_r, on=s3d.bbox(parts[1], "+X-Z"),
              kind="revolute", axis="Z", range=(0, 105))
    parts.append(door_l)
    parts.append(door_r)
    return s3d.assembly("tv_stand_corner_glass_doors", *parts)
