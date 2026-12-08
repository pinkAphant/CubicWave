"""Blanket display ladder with folded plaid and knit throws."""
import sand3d as s3d

WIDTH = 540
DEPTH = 280
HEIGHT = 1680
RAIL = 42
RUNG = 30
RUNG_Z = (220, 500, 780, 1060, 1340)
PINE = ("pine", "#8F633A")
PLAID = ("fabric", "#C45224")
KNIT = ("fabric", "#D89E28")


def build():
    parts = []
    for side, x in (("left", -249), ("right", 249)):
        parts.append(s3d.at(s3d.material(s3d.box(f"{side}_ladder_rail", RAIL, DEPTH, HEIGHT), *PINE), x=x, z=0))
    for i, z in enumerate(RUNG_Z):
        parts.append(s3d.at(s3d.material(s3d.box(f"rustic_rung_{i}", WIDTH - 2 * RAIL, RUNG, RUNG), *PINE), z=z))
    parts.append(s3d.at(s3d.material(s3d.box("folded_plaid_throw", 300, 150, 24), *PLAID), x=-70, y=-20, z=530))
    parts.append(s3d.at(s3d.material(s3d.box("plaid_throw_folded_edge", 280, 130, 18), *PLAID), x=-70, y=-20, z=554))
    parts.append(s3d.at(s3d.material(s3d.box("folded_knit_throw", 280, 150, 24), *KNIT), x=70, y=-20, z=1090))
    parts.append(s3d.at(s3d.material(s3d.box("knit_throw_folded_edge", 260, 130, 18), *KNIT), x=70, y=-20, z=1114))
    return s3d.assembly("sd_orchard_ladder_blanket_quilt_ladder", *parts)
