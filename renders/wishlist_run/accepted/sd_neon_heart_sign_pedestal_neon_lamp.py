"""Weighted circular desk neon heart lamp with pink neon tube and battery switch."""
import sand3d as s3d

WHITE = ("plastic", "#EAE6EC")
PINK = ("light", "#FF428E")
DARK = ("plastic", "#2A2D34")

WIDTH = 260
DEPTH = 140
HEIGHT = 380


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("weighted_base", 260, 24), *WHITE), z=0)
        parts.append(base)

    # Battery switch on base
    parts.append(s3d.at(s3d.material(s3d.box("battery_switch", 24, 16, 14), *DARK), y=-62, z=24))

    # Vertical stem connecting base to heart
    parts.append(s3d.at(s3d.material(s3d.box("heart_stem", 18, 18, 110), *WHITE), z=24))

    # Pink neon heart tube (stylized 2D heart extruded)
    heart_pts = [
        (0, -90),
        (-75, -15),
        (-95, 45),
        (-75, 95),
        (-35, 105),
        (0, 65),
        (35, 105),
        (75, 95),
        (95, 45),
        (75, -15),
    ]
    heart = s3d.extrude("neon_heart_tube", s3d.poly(heart_pts), 24)
    heart = s3d.at(s3d.material(heart, *PINK), y=12, z=270, rx=90)
    parts.append(heart)

    return s3d.assembly("sd_neon_heart_sign_pedestal_neon_lamp", *parts)
