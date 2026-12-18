"""Weighted circular desk neon heart lamp with pink neon tube and battery switch."""
import sand3d as s3d

WHITE_PLASTIC = ("plastic", "#EAE6EC")
NEON_PINK = ("light", "#FF428E")
SWITCH_DARK = ("plastic", "#2A2D34")

BASE_D = 140
BASE_H = 24
STEM_H = 110


def build():
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("weighted_base", BASE_D, BASE_H), *WHITE_PLASTIC), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("heart_stem", 18, STEM_H), *WHITE_PLASTIC), z=BASE_H)

    # Pink neon heart tube (260 x 140 x 246) seated on stem at z=134
    heart_pts = [
        (0, 0),
        (-130, 80),
        (-130, 160),
        (-65, 220),
        (0, 160),
        (65, 220),
        (130, 160),
        (130, 80),
    ]
    heart = s3d.at(
        s3d.material(s3d.extrude("neon_heart_tube", s3d.poly(heart_pts), 18), *NEON_PINK),
        x=0,
        y=9,
        z=BASE_H + STEM_H,
        rx=90,
    )

    switch = s3d.at(s3d.material(s3d.box("battery_switch", 24, 16, 12), *SWITCH_DARK), x=42, y=-24, z=BASE_H)

    return s3d.assembly("sd_neon_heart_sign_pedestal_neon_lamp", base, stem, heart, switch)
