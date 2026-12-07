"""1-gallon lime-green antifreeze engine coolant jug with integrated handle cutout and plaque."""
import sand3d as s3d

JUG_GREEN = ("glossy_plastic", "#58C438")
CAP_WHITE = ("plastic", "#F2F2EC")
PLAQUE_YELLOW = ("plastic", "#F0C828")
PLAQUE_BLACK = ("painted_metal", "#1E2024")

W, D, H = 190, 120, 300


def build():
    parts = []
    # Chamfered jug body (190 x 120 x 240) with cut-through side finger-loop handle cutout
    body_raw = s3d.extrude("coolant_jug_body", s3d.rect(190, 120, chamfer=14), 240)
    body_raw = s3d.at(s3d.material(body_raw, *JUG_GREEN), z=0)

    # Finger-loop cutout on +X handle side
    handle_hole = s3d.at(s3d.box("handle_finger_cutout", 34, 132, 92), x=50, y=0, z=118)
    body = s3d.cut(body_raw, handle_hole)
    parts.append(body)

    # Sloped upper shoulder + neck + white plastic cap (z=238..300)
    shoulder = s3d.at(
        s3d.material(s3d.box("jug_upper_shoulder", 136, 96, 26), *JUG_GREEN),
        x=-16, y=0, z=236,
    )
    parts.append(shoulder)

    with s3d.facets(10):
        neck = s3d.at(
            s3d.material(s3d.cylinder("jug_spout_neck", 46, 20), *JUG_GREEN),
            x=-42, y=0, z=260,
        )
        cap = s3d.at(
            s3d.material(s3d.cylinder("jug_screw_cap", 52, 24), *CAP_WHITE),
            x=-42, y=0, z=276,
        )
        parts.extend([neck, cap])

    # Crisp yellow-and-black front warning plaque
    plaque_bg = s3d.at(
        s3d.material(s3d.box("warning_plaque_yellow", 92, 10, 118), *PLAQUE_YELLOW),
        x=-24, y=-56, z=78,
    )
    plaque_stripe = s3d.at(
        s3d.material(s3d.box("warning_plaque_stripe", 84, 10, 24), *PLAQUE_BLACK),
        x=-24, y=-58, z=160,
    )
    parts.extend([plaque_bg, plaque_stripe])

    return s3d.assembly("garage_coolant_jug", *parts)
