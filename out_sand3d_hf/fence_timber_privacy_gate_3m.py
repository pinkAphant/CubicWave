"""Suburban 3000mm pine privacy fence containing a real hinged backyard walk
gate at z=0 (3000x160x1950mm). Fixed plank side panels flank a 1040mm opening
framed by walnut jamb posts; Z-braced pine gate leaf with black steel strap
hinges and thumb latch on joint gate_hinge (revolute Z, 0..115 deg).
"""
import math

import sand3d as s3d

WALNUT = ("walnut", "#5E3A20")
PINE = ("pine", "#C9A86A")
STEEL = ("steel", "#262A2E")

PIECE_META = {"mass_kg": {"gate_hinge": 22.0}}


def side_panel(parts, prefix, x0, x1):
    xc = (x0 + x1) // 2
    w = x1 - x0
    for zr, tag in ((300, "bot"), (980, "mid"), (1660, "top")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"{prefix}_rail_{tag}", w, 40, 90),
                   x=xc, y=12, z=zr), *PINE))
    n = w // 145
    for k in range(n):
        xp = x0 + 72 + k * 145
        plank = s3d.chamfer(s3d.box(f"{prefix}_plank_{k}", 141, 24, 1900), 6,
                            edges="top")
        parts.append(s3d.material(s3d.at(plank, x=xp, y=-20, z=50), *PINE))


def build():
    parts = []
    posts = {}
    for px, tag in ((-1440, "post_w"), (1440, "post_e"),
                    (-580, "jamb_w"), (580, "jamb_e")):
        posts[tag] = s3d.material(
            s3d.at(s3d.box(tag, 120, 140, 1950), x=px, z=0), *WALNUT)
        parts.append(posts[tag])
    side_panel(parts, "panel_w", -1380, -640)
    side_panel(parts, "panel_e", 640, 1380)

    # --- Z-braced pine gate leaf: 1000 wide x 60 deep x 1880 tall ---
    leaf = []
    for k in range(7):
        xp = -432 + k * 144
        plank = s3d.chamfer(s3d.box(f"gate_plank_{k}", 140, 28, 1880), 6,
                            edges="top")
        leaf.append(s3d.material(s3d.at(plank, x=xp, y=-16, z=35), *PINE))
    for zr, tag in ((180, "bot"), (1700, "top")):
        leaf.append(s3d.material(
            s3d.at(s3d.box(f"gate_batten_{tag}", 1000, 24, 120),
                   x=0, y=-42, z=zr), *PINE))
    leaf.append(s3d.material(s3d.at(
        s3d.box("gate_zbrace", 120, 24, 1654), x=-440, y=-38, z=300,
        ry=32.2), *PINE))
    for j, zr in enumerate((260, 1620)):
        leaf.append(s3d.material(
            s3d.at(s3d.box(f"strap_hinge_{j}", 220, 16, 50),
                   x=-460, y=-58, z=zr), *STEEL))
    leaf.append(s3d.material(
        s3d.at(s3d.box("thumb_latch", 60, 70, 140), x=500, y=-55, z=1000), *STEEL))
    gate = s3d.group("gate_leaf", *leaf)
    s3d.joint("gate_hinge", gate, on=s3d.bbox(posts["jamb_w"], "+X"),
              kind="revolute", axis="Z", range=(0, 115))
    parts.append(gate)

    return s3d.assembly("fence_timber_privacy_gate_3m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/fence_timber_privacy_gate_3m.glb")
