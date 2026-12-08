"""Freestanding haunted prison window grille with skeleton hands gripping bars."""
import sand3d as s3d

CONCRETE = ("concrete", "#5E6164")
STEEL = ("steel", "#22252A")
BONE = ("ceramic", "#E6DFD2")

WIDTH = 980
DEPTH = 220
HEIGHT = 1280


def build():
    parts = []
    # Stone sill base seated at z=0
    sill = s3d.at(s3d.material(s3d.box("stone_sill_base", WIDTH, DEPTH, 140), *CONCRETE), z=0)
    parts.append(sill)

    # Outer steel frame posts and lintel
    for side, sx in [("left", -450), ("right", 450)]:
        post = s3d.at(s3d.material(s3d.box(f"frame_post_{side}", 80, 80, HEIGHT - 140), *STEEL), x=sx, z=140)
        parts.append(post)

    lintel = s3d.at(s3d.material(s3d.box("frame_lintel", WIDTH, 80, 80), *STEEL), z=HEIGHT - 80)
    mid_rail = s3d.at(s3d.material(s3d.box("frame_mid_rail", WIDTH - 160, 40, 40), *STEEL), z=640)
    parts.extend([lintel, mid_rail])

    # 5 vertical prison bars
    for i, bx in enumerate([-300, -150, 0, 150, 300]):
        bar = s3d.at(s3d.material(s3d.box(f"prison_bar_{i}", 24, 24, HEIGHT - 220), *STEEL), x=bx, z=140)
        parts.append(bar)

    # Two skeleton hands gripping center rods at z=640
    with s3d.facets(6):
        for side, hx in [("left", -75), ("right", 75)]:
            palm = s3d.at(s3d.material(s3d.box(f"skeleton_palm_{side}", 64, 44, 72), *BONE), x=hx, y=-34, z=610)
            fingers = s3d.at(s3d.material(s3d.box(f"skeleton_fingers_{side}", 56, 24, 48), *BONE), x=hx, y=-34, z=664)
            parts.extend([palm, fingers])

    return s3d.assembly("sd_skeleton_cage_window_bar_escape", *parts)
