"""Stylized low-poly festival porta-potty cabin with vented louvers and latch door."""
import sand3d as s3d

BLUE = ("plastic", "#2868A8")
WHITE = ("plastic", "#EEF2F6")
DARK = ("plastic", "#22262C")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Hollowed molded plastic cabin shell (1180 x 1180 x 2140)
    outer = s3d.at(s3d.material(s3d.box("cabin_outer", 1180, 1180, 2140), *BLUE), z=0)
    inner = s3d.at(s3d.box("cabin_inner", 1080, 1080, 2040), z=50)
    door_cut = s3d.at(s3d.box("door_cut", 680, 120, 1860), y=-560, z=50)
    parts.append(s3d.cut(outer, inner, door_cut))

    # Translucent roof cap (z=2140..2220) + top vent fin (z=2220..2320)
    roof = s3d.at(s3d.material(s3d.box("roof_cap", 1180, 1180, 80), *WHITE), z=2140)
    fin = s3d.at(s3d.material(s3d.box("roof_vent_fin", 420, 180, 100), *WHITE), z=2220)
    parts.extend([roof, fin])

    # Latch door on front (-Y)
    door = s3d.at(s3d.material(s3d.box("latch_door", 660, 40, 1840), *BLUE), y=-570, z=60)
    latch = s3d.at(s3d.material(s3d.box("door_latch", 40, 24, 120), *DARK), x=240, y=-590, z=980)
    parts.extend([door, latch])

    # Vented side louvers on +X and -X
    with s3d.facets(8):
        for sx in (-590, 590):
            for lz in (1420, 1540, 1660):
                parts.append(s3d.at(s3d.material(s3d.box(f"louver_{sx}_{lz}", 20, 360, 40), *DARK), x=sx, z=lz))

    return s3d.assembly("ev_event_generator_portable_toilet_cabin", *parts)
