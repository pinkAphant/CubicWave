"""Stylized low-poly midway welcome arch gantry with twin lattice towers and bulb-lit header."""
import sand3d as s3d

STEEL = ("steel", "#C8D0D8")
RED = ("painted_metal", "#E03828")
BULB = ("light", "#FFE898")

W, D, H = 3000, 620, 3000


def build():
    parts = []
    with s3d.facets(8):
        for side, tx in [("left", -1250), ("right", 1250)]:
            parts.append(s3d.at(s3d.material(s3d.box(f"tower_base_{side}", 420, 420, 80), *STEEL), x=tx, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"tower_post_f_{side}", 90, 90, 2200), *STEEL), x=tx, y=-140, z=80))
            parts.append(s3d.at(s3d.material(s3d.box(f"tower_post_b_{side}", 90, 90, 2200), *STEEL), x=tx, y=140, z=80))
            for bz in (520, 1020, 1520, 2020):
                parts.append(s3d.at(s3d.material(s3d.box(f"tower_tie_{side}_{bz}", 110, 320, 60), *STEEL), x=tx, z=bz))

        # Arched header sign (spans full 3000 mm width)
        parts.append(s3d.at(s3d.material(s3d.box("header_sign_board", 3000, 120, 560), *RED), z=2440))
        parts.append(s3d.at(s3d.material(s3d.box("header_sign_crown", 2880, 140, 120), *RED), z=2880))

        # Glowing marquee bulbs along top and bottom of header
        for bx in (-1200, -800, -400, 0, 400, 800, 1200):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"bulb_top_{bx}", 80), *BULB), x=bx, y=-70, z=2860))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"bulb_bot_{bx}", 80), *BULB), x=bx, y=-70, z=2400))

    return s3d.assembly("ev_midway_signage_welcome_arch_gantry", *parts)
