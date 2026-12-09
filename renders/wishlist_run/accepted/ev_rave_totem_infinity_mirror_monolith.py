"""Stylized low-poly infinity-mirror rave totem monolith."""
import sand3d as s3d

STEEL = ("steel", "#20242A")
MIRROR = ("glass", "#283C4E")
NEON = ("light", "#40F0FF")
CHROME = ("chrome", "#D0D8E0")


def build():
    parts = []
    # Base plinth at z=0
    plinth = s3d.at(s3d.material(s3d.box("monolith_plinth", 780, 520, 120), *STEEL), z=0)
    parts.append(plinth)

    # Tall steel monolith frame (z=120..2450)
    back_wall = s3d.at(s3d.material(s3d.box("monolith_back", 780, 120, 2330), *STEEL), y=200, z=120)
    left_pillar = s3d.at(s3d.material(s3d.box("monolith_left", 120, 400, 2330), *STEEL), x=-330, y=-60, z=120)
    right_pillar = s3d.at(s3d.material(s3d.box("monolith_right", 120, 400, 2330), *STEEL), x=330, y=-60, z=120)
    top_cap = s3d.at(s3d.material(s3d.box("monolith_top", 780, 520, 120), *STEEL), z=2330)
    parts.extend([back_wall, left_pillar, right_pillar, top_cap])

    # Deep recessed mirror glass pane
    mirror_pane = s3d.at(s3d.material(s3d.box("infinity_mirror_pane", 520, 24, 2080), *MIRROR), y=128, z=180)
    parts.append(mirror_pane)

    # Neon LED strips lining the mirror recess
    for sx in (-280, 280):
        strip = s3d.at(s3d.material(s3d.box(f"neon_side_{sx}", 24, 24, 2080), *NEON), x=sx, y=104, z=180)
        parts.append(strip)
    top_strip = s3d.at(s3d.material(s3d.box("neon_top", 584, 24, 24), *NEON), y=104, z=2260)
    parts.append(top_strip)

    return s3d.assembly("ev_rave_totem_infinity_mirror_monolith", *parts)
