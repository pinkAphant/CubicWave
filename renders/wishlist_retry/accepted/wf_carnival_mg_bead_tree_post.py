"""Mardi Gras wrought-iron lamppost draped in purple, green, and gold beads."""
import math
import sand3d as s3d

STEEL = ("steel", "#22252A")
PURPLE = ("plastic", "#6E2585")
GREEN = ("plastic", "#24A148")
GOLD = ("plastic", "#F5C518")
LIGHT = ("light", "#FFE49A")

BEAD_COLORS = [PURPLE, GREEN, GOLD]


def build():
    parts = []
    with s3d.facets(8):
        # Stepped fluted base seated at z=0
        base1 = s3d.at(s3d.material(s3d.cylinder("lamppost_base_1", 420, 120), *STEEL), z=0)
        base2 = s3d.at(s3d.material(s3d.cylinder("lamppost_base_2", 300, 140), *STEEL), z=120)
        pole = s3d.at(s3d.material(s3d.cylinder("lamppost_pole", 96, 1880), *STEEL), z=260)
        parts.extend([base1, base2, pole])

        # Crossbar arms for hanging bead strands
        crossbar = s3d.at(s3d.material(s3d.box("lamppost_crossbar", 480, 36, 36), *STEEL), z=1780)
        parts.append(crossbar)

        # Lantern housing + glowing bulb
        lantern_base = s3d.at(s3d.material(s3d.box("lantern_base", 220, 220, 36), *STEEL), z=2140)
        lantern_glass = s3d.at(s3d.material(s3d.box("lantern_glass", 160, 160, 140), *LIGHT), z=2176)
        lantern_cap = s3d.at(s3d.material(s3d.cone("lantern_cap", 260, 90, d2=36), *STEEL), z=2316)
        parts.extend([lantern_base, lantern_glass, lantern_cap])

        # 14 looping Mardi Gras bead strands (3 on pole, 11 draped from crossbar)
        for i in range(14):
            if i < 3:
                bx = 0
                by = -56 if i % 2 == 0 else 56
                bz = 1420 + i * 180
                strand = s3d.at(
                    s3d.material(s3d.cylinder(f"bead_strand_{i}", 24, 320), *BEAD_COLORS[i % 3]),
                    x=bx, y=by, z=bz,
                )
            else:
                bx = -200 + (i - 3) * 40
                strand = s3d.at(
                    s3d.material(s3d.cylinder(f"bead_strand_{i}", 22, 260), *BEAD_COLORS[i % 3]),
                    x=bx, y=0, z=1520,
                )
            parts.append(strand)

    return s3d.assembly("wf_carnival_mg_bead_tree_post", *parts)
