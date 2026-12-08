"""4-liter automotive antifreeze coolant jug with hollow side handle."""
import sand3d as s3d

GREEN = ("plastic", "#42B858")
DARK = ("plastic", "#242628")
WHITE = ("plastic", "#F2F2EC")


def build():
    parts = []
    # Main 4L bottle body (140 x 220 x 240)
    body = s3d.at(s3d.material(s3d.box("jug_body", 140, 220, 240), *GREEN), z=0)
    parts.append(body)

    # Hollow side handle (offset +Y so it stays within 220 mm total Y)
    h_top = s3d.at(s3d.material(s3d.box("handle_top", 44, 120, 24), *GREEN), x=92, y=50, z=196)
    h_bot = s3d.at(s3d.material(s3d.box("handle_bot", 44, 120, 24), *GREEN), x=92, y=50, z=96)
    h_out = s3d.at(s3d.material(s3d.box("handle_outer", 24, 120, 124), *GREEN), x=102, y=50, z=96)
    parts.extend([h_top, h_bot, h_out])

    # Level sight-strip on front (-Y)
    sight = s3d.at(s3d.material(s3d.box("sight_strip", 24, 12, 140), *WHITE), x=0, y=-110, z=50)
    parts.append(sight)

    # Angled neck + screw cap (total Z = 310 mm)
    with s3d.facets(10):
        neck = s3d.at(s3d.material(s3d.cylinder("jug_neck", 56, 40), *GREEN), x=-20, y=-60, z=240)
        cap = s3d.at(s3d.material(s3d.cylinder("screw_cap", 64, 30), *DARK), x=-20, y=-60, z=280)
    parts.extend([neck, cap])

    return s3d.assembly("longdrive_coolant_jug_4l", *parts)
