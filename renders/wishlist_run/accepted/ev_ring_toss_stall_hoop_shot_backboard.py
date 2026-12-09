"""Stylized low-poly ring toss stall with twin basketball backboards and ball-return nets."""
import sand3d as s3d

WOOD = ("oak", "#B87A42")
STEEL = ("steel", "#D84220")
FABRIC = ("fabric", "#244888")
CHROME = ("chrome", "#D0D6DC")
LIGHT = ("light", "#FFE45E")


def build():
    parts = []
    # Main stall counter deck at z=0..860
    parts.append(s3d.at(s3d.material(s3d.box("stall_counter", 2200, 1800, 860), *WOOD), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 2240, 1840, 40), *STEEL), z=860))

    # Twin carnival basketball backboards rising to z=2850
    for side, bx in [("left", -620), ("right", 620)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"backboard_{side}", 960, 40, 720), *CHROME), x=bx, y=780, z=2130))
        with s3d.facets(12):
            parts.append(s3d.at(s3d.material(s3d.torus(f"hoop_rim_{side}", 320, 24), *STEEL), x=bx, y=620, z=2130))
            parts.append(s3d.at(s3d.material(s3d.cone(f"chain_cone_{side}", 300, 220, d2=120), *CHROME), x=bx, y=620, z=1910))

    # Deep fabric side ball-return nets
    parts.append(s3d.at(s3d.material(s3d.box("return_net_left", 40, 1400, 1100), *FABRIC), x=-1080, y=0, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("return_net_right", 40, 1400, 1100), *FABRIC), x=1080, y=0, z=900))

    # Overhead canopy light bar
    parts.append(s3d.at(s3d.material(s3d.box("canopy_light", 2000, 120, 60), *LIGHT), y=780, z=2790))
    return s3d.assembly("ev_ring_toss_stall_hoop_shot_backboard", *parts)
