"""Stylized low-poly infinity mirror monolith rave totem."""
import sand3d as s3d

STEEL = ("steel", "#20242A")
MIRROR = ("glass", "#283C4E")
NEON = ("light", "#40F0FF")
CHROME = ("chrome", "#D0D8E0")


def build():
    parts = []
    # Base plinth seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("monolith_plinth", 780, 520, 120), *STEEL), z=0)
    parts.append(plinth)

    # Tall steel monolith frame (z=120..2450)
    frame_outer = s3d.at(s3d.material(s3d.box("monolith_frame", 780, 420, 2330), *STEEL), z=120)
    frame_cut = s3d.at(s3d.box("monolith_frame_cut", 620, 420, 2170), z=200)
    frame = s3d.cut(frame_outer, frame_cut)
    parts.append(frame)

    # Deep recessed mirror pane
    mirror_pane = s3d.at(s3d.material(s3d.box("infinity_mirror_pane", 620, 40, 2170), *MIRROR), y=120, z=200)
    parts.append(mirror_pane)

    # Neon LED strips lining the mirror recess
    for sx in (-300, 300):
        strip_v = s3d.at(s3d.material(s3d.box(f"neon_led_v_{sx}", 24, 24, 2150), *NEON), x=sx, y=80, z=210)
        parts.append(strip_v)
    strip_top = s3d.at(s3d.material(s3d.box("neon_led_top", 620, 24, 24), *NEON), y=80, z=2350)
    parts.append(strip_top)

    return s3d.assembly("ev_rave_totem_infinity_mirror_monolith", *parts)
