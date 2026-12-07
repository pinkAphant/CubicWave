"""Portable red 25L HDPE outboard marine fuel tank with carry handle and gauge cap (510x340x245 mm)."""
import sand3d as s3d

MAR_RED = ("plastic", "#C42A24")
BLK = ("plastic", "#222428")
BRASS = ("brass", "#C49A42")


def build():
    parts = []
    parts.append(s3d.chamfer(s3d.material(s3d.box("tank_body", 510, 340, 205), *MAR_RED), 18))
    # Integrated top handle bridge
    parts.append(s3d.at(s3d.material(s3d.box("handle_top", 180, 42, 26), *MAR_RED), x=-95, z=218))
    parts.append(s3d.at(s3d.material(s3d.box("h_p1", 32, 42, 34), *MAR_RED), x=-170, z=195))
    parts.append(s3d.at(s3d.material(s3d.box("h_p2", 32, 42, 34), *MAR_RED), x=-20, z=195))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("gauge_cap", 68, 34), *BLK), x=145, y=-75, z=202))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hose_barb", 26, 36), *BRASS), x=145, y=68, z=202))
    asm = s3d.assembly("fuel_tank_marine_25l", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
