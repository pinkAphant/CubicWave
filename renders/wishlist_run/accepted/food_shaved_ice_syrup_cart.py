"""Tropical shaved-ice snowcone cart with syrup bottle rack (1220x680x2050mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#38B6FF")
TRIM = ("painted_metal", "#F4F4F0")
CHROME = ("chrome", "#D8DEE6")
THATCH = ("bark", "#C9A66B")
SYRUPS = [
    ("glass", "#FF595E"),
    ("glass", "#FFCA3A"),
    ("glass", "#42D498"),
    ("glass", "#2A68C8"),
    ("glass", "#9B5DE5"),
    ("glass", "#F15BB5"),
]


def build():
    parts = []
    with s3d.facets(12):
        for i, (wx, sy) in enumerate(((-420, -240), (420, -240), (-420, 240), (420, 240))):
            parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_%d" % i, 240, 44), *CHROME), x=wx, y=sy, z=120, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("cart_body", 960, 560, 680), *BODY), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 1040, 640, 44), *TRIM), z=860))
    parts.append(s3d.at(s3d.material(s3d.box("shaver_base", 260, 260, 220), *CHROME), x=-280, z=904))
    parts.append(s3d.at(s3d.material(s3d.box("shaver_hopper", 220, 220, 260), *CHROME), x=-280, z=1124))
    parts.append(s3d.at(s3d.material(s3d.box("syrup_rack", 420, 180, 32), *TRIM), x=220, z=904))
    with s3d.facets(8):
        for i, mat in enumerate(SYRUPS):
            parts.append(s3d.at(s3d.material(s3d.cylinder("syrup_%d" % i, 64, 180), *mat), x=60 + i * 72, y=0, z=936))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_post_l", 44, 44, 920), *TRIM), x=-440, y=-240, z=904))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_post_r", 44, 44, 920), *TRIM), x=-440, y=240, z=904))
    parts.append(s3d.at(s3d.material(s3d.wedge("thatch_canopy", 1180, 680, 220), *THATCH), z=1830))
    return s3d.assembly("food_shaved_ice_syrup_cart", *parts)
