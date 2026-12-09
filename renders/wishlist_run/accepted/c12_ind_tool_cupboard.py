"""Rust C12 industrial skin tool cupboard seated at z=0: safety orange and dark slate tall wooden tool cupboard with double doors, padlock latch, and blueprint cubby.

Envelope: 500 x 800 x 1450 mm (X x Y x Z).
"""
import sand3d as s3d

ORANGE = ("painted_metal", "#F06418")
SLATE = ("painted_metal", "#2F353B")
STEEL = ("brushed_steel", "#AEB6BE")
PAPER = ("plastic", "#E8E4D8")

W, D, H = 500, 800, 1450


def build():
    parts = []
    # Four corner feet (z=0..60)
    for i, (fx, fy) in enumerate(((-210, -360), (210, -360), (-210, 360), (210, 360))):
        parts.append(s3d.at(s3d.material(s3d.box("foot_%d" % i, 60, 60, 60), *SLATE), x=fx, y=fy, z=0))

    # Hollowed cupboard carcass (z=60..1450)
    carcass = s3d.at(s3d.material(s3d.box("cupboard_carcass", W, D, H - 60), *ORANGE), z=60)
    cavity = s3d.at(s3d.box("cupboard_cavity", W - 60, D - 60, H - 120), z=90)
    parts.append(s3d.cut(carcass, cavity))

    # Interior shelves
    for i, sz in enumerate((520, 940)):
        parts.append(s3d.at(s3d.material(s3d.box("shelf_%d" % i, W - 60, D - 60, 24), *SLATE), z=sz))

    # Twin front doors (front at -Y)
    for i, dx in enumerate((-115, 115)):
        parts.append(s3d.at(s3d.material(s3d.box("door_%d" % i, 220, 24, 1300), *SLATE), x=dx, y=-388, z=90))
    # Padlock latch across the door seam
    parts.append(s3d.at(s3d.material(s3d.box("padlock_latch", 60, 30, 90), *STEEL), x=0, y=-405, z=700))

    # Side blueprint cubby with rolled paper
    cubby = s3d.at(s3d.material(s3d.box("blueprint_cubby", 120, 200, 300), *SLATE), x=290, y=200, z=900)
    cubby_cav = s3d.at(s3d.box("cubby_cavity", 90, 170, 270), x=290, y=200, z=930)
    parts.append(s3d.cut(cubby, cubby_cav))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("blueprint_roll", 60, 240), *PAPER), x=290, y=200, z=930))

    return s3d.assembly("c12_ind_tool_cupboard", *parts)
