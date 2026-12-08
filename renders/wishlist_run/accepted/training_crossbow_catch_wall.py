"""Crossbow Bolt-Catch Range Wall 1440x540x1820 mm seated at z=0: oak timber frame, stacked straw bales, paper bullseye."""
import sand3d as s3d

OAK = ("oak", "#6B462A")
STRAW = ("sand", "#C8AA6A")
PAPER = ("fabric", "#F2EDE0")
RED = ("painted_metal", "#C43228")


def build():
    parts = []
    # Oak timber frame (1440 x 540 x 1820)
    for sx in (-680, 680):
        for sy in (-230, 230):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 80, 80, 1820), *OAK), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_beam", 1440, 540, 80), *OAK), z=1740))
    parts.append(s3d.at(s3d.material(s3d.box("back_panel", 1360, 40, 1660), *OAK), y=230, z=80))

    # Stacked compressed straw bales
    for bz in (80, 340, 600):
        parts.append(s3d.at(s3d.material(s3d.box(f"bale_{bz}", 1240, 420, 240), *STRAW), y=-20, z=bz))

    # Square paper bullseye sheet + red rings
    parts.append(s3d.at(s3d.material(s3d.box("target_sheet", 480, 20, 480), *PAPER), y=-240, z=860))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ring_outer", 320, 16), *RED), y=-248, z=1100, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ring_inner", 140, 24), *PAPER), y=-252, z=1100, rx=90))
    return s3d.assembly("training_crossbow_catch_wall", *parts)
