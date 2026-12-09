"""Stylized low-poly raked 25-degree side-stage wing truss on outrigger feet with 3 blinder pods."""
import math
import sand3d as s3d

ALU = ("aluminium", "#C8D0D8")
STEEL = ("steel", "#2D323A")
BLINDER = ("light", "#FFE28A")

WIDTH = 2200
DEPTH = 850
HEIGHT = 2800


def build():
    parts = []
    # Heavy outrigger feet at z=0..60
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"outrigger_foot_{sx}", 220, DEPTH, 60), *STEEL), x=sx * 990, z=0))

    # Vertical base posts (z=60..1200)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"base_post_{sx}", 80, 80, 1140), *ALU), x=sx * 990, z=60))

    # Raked 25-degree wing truss beams (z=1200..2800)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"wing_chord_f_{sx}", 70, 70, 1640), *ALU), x=sx * 990, y=-220, z=1160, rx=-25))
        parts.append(s3d.at(s3d.material(s3d.box(f"wing_chord_b_{sx}", 70, 70, 1640), *ALU), x=sx * 990, y=220, z=1160, rx=25))

    # Top horizontal cross truss beam at z=2730..2800
    parts.append(s3d.at(s3d.material(s3d.box("top_cross_beam", WIDTH, 120, 70), *ALU), z=HEIGHT - 70))

    # 3 vertical blinder pods mounted on front face
    with s3d.facets(12):
        for i, bx in enumerate((-600, 0, 600)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"blinder_pod_{i}", 180, 140), *BLINDER), x=bx, y=-260, z=1400, rx=90))

    return s3d.assembly("ev_truss_rig_angled_wing_truss", *parts)
