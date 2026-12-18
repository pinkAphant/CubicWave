"""Metric 480x920x420 mm tapered wooden coffin party ice cooler seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#3F2718")
ICE = ("snow", "#EAF6FA")
POTION = ("glass", "#15803D")
BRASS = ("brass", "#C99A3E")


def build():
    parts = []
    # Short feet at z=0
    for fx in (-160, 160):
        for fy in (-320, 320):
            parts.append(s3d.at(s3d.material(s3d.box(f"cooler_foot_{fx}_{fy}", 40, 40, 40), *OAK), x=fx, y=fy, z=0))

    # Hexagonal coffin tub (480 x 920 x 260) hollowed inside
    outer_tub = s3d.at(s3d.material(s3d.extrude("coffin_tub", s3d.poly([(0, -460), (240, -280), (240, 280), (0, 460), (-240, 280), (-240, -280)]), 260), *OAK), z=40)
    inner_tub = s3d.at(s3d.box("coffin_tub_cavity", 420, 860, 220), z=90)
    tub = s3d.cut(outer_tub, inner_tub)
    parts.append(tub)

    # Brass bands around tub
    for bz in (80, 220):
        parts.append(s3d.at(s3d.material(s3d.box(f"cooler_brass_band_{bz}", 484, 924, 16), *BRASS), z=bz))

    # Snow ice fill inside tub
    parts.append(s3d.at(s3d.material(s3d.box("cooler_ice_fill", 400, 840, 60), *ICE), z=90))

    # Potion bottles resting on ice
    with s3d.facets(6):
        for i, bx in enumerate((-120, 0, 120)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"potion_bottle_{i}", 64, 140), *POTION), x=bx, y=-100, z=150))

    # Hinged lid propped open at z=420 (top of tub)
    lid_panel = s3d.at(s3d.material(s3d.extrude("cooler_lid_panel", s3d.poly([(0, -460), (240, -280), (240, 280), (0, 460), (-240, 280), (-240, -280)]), 24), *OAK), z=300)
    lid_cross = s3d.at(s3d.material(s3d.box("cooler_lid_cross", 40, 280, 16), *BRASS), z=324)
    lid_grp = s3d.group("cooler_lid_group", lid_panel, lid_cross)
    s3d.at(lid_grp, z=120)
    s3d.joint("lid_hinge", lid_grp, on=s3d.bbox(tub, "+X+Z"), kind="revolute", axis="X", range=(0, 95))
    parts.append(lid_grp)

    return s3d.assembly("hallow_coffin_ice_cooler", *parts)
