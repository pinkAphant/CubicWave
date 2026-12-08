"""Stylized low-poly backlit liquor display riser with 9 faceted bottles."""
import sand3d as s3d

PLASTIC = ("plastic", "#D8EEF8")
LIGHT = ("light", "#40C8FF")
GLASS = ("glass", "#48A868")

WIDTH = 1400
DEPTH = 420
HEIGHT = 380


def build():
    parts = []
    # 3-step backlit display riser (z=0..120)
    step_1 = s3d.at(s3d.material(s3d.box("backlit_riser_step_1", WIDTH, DEPTH, 40), *PLASTIC), z=0)
    step_2 = s3d.at(s3d.material(s3d.box("backlit_riser_step_2", WIDTH - 120, DEPTH - 100, 40), *PLASTIC), y=30, z=40)
    step_3 = s3d.at(s3d.material(s3d.box("backlit_riser_step_3", WIDTH - 240, DEPTH - 200, 40), *PLASTIC), y=60, z=80)
    parts.extend([step_1, step_2, step_3])

    # Glowing cyan backlit light bar along rear edge (z=120..380)
    back_glow = s3d.at(s3d.material(s3d.box("backlit_cyan_glow_bar", WIDTH - 240, 24, 260), *LIGHT), y=160, z=120)
    parts.append(back_glow)

    # 9 faceted glass bottle silhouettes seated on the 3 steps
    with s3d.facets(6):
        for i in range(9):
            bx = -520 + i * 130
            if i < 3:
                by, bz = -140, 40
            elif i < 6:
                by, bz = -40, 80
            else:
                by, bz = 40, 120
            bottle = s3d.at(s3d.material(s3d.cylinder(f"glass_bottle_{i + 1}", 64, 180), *GLASS), x=bx, y=by, z=bz)
            parts.append(bottle)

    return s3d.assembly("ev_vip_lounge_backlit_bottle_riser", *parts)
