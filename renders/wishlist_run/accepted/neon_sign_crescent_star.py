"""Late-night lounge glass neon moon sign seated on steel stand with crescent and stars."""
import sand3d as s3d

STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#D4EEF4")
MOON_LIGHT = ("light", "#FFE45E")
STAR_LIGHT = ("light", "#48E8FF")

W, D, H = 480, 65, 520


def build():
    parts = []
    # Steel base plate seated at z=0
    base_plate = s3d.at(s3d.material(s3d.box("steel_base_plate", 220, 65, 16), *STEEL), z=0)
    # Twin steel stand posts connecting base to glass backing
    post_l = s3d.at(s3d.material(s3d.box("stand_post_l", 18, 18, 120), *STEEL), x=-110, y=10, z=16)
    post_r = s3d.at(s3d.material(s3d.box("stand_post_r", 18, 18, 120), *STEEL), x=110, y=10, z=16)
    parts.extend([base_plate, post_l, post_r])

    # Frosted glass backing panel (480 x 12 x 400 at y=16..28, z=120..520)
    glass_panel = s3d.at(s3d.material(s3d.box("glass_backing_panel", 480, 12, 400), *GLASS), y=22, z=120)
    parts.append(glass_panel)

    # Glowing yellow crescent moon (outer circle minus offset inner circle)
    moon_outer = s3d.at(s3d.extrude("crescent_moon", s3d.polygon(12, 260), 16), y=16, z=320, rx=90)
    moon_cut = s3d.at(s3d.extrude("crescent_cut", s3d.polygon(12, 220), 24), x=75, y=16, z=340, rx=90)
    moon = s3d.material(s3d.cut(moon_outer, moon_cut), *MOON_LIGHT)
    parts.append(moon)

    # Glowing cyan stars
    with s3d.facets(4):
        star_main = s3d.at(s3d.material(s3d.sphere("star_main", 56), *STAR_LIGHT), x=-140, y=8, z=340)
        star_small_1 = s3d.at(s3d.material(s3d.sphere("star_small_1", 32), *STAR_LIGHT), x=-150, y=8, z=210)
        star_small_2 = s3d.at(s3d.material(s3d.sphere("star_small_2", 32), *STAR_LIGHT), x=150, y=8, z=420)
        parts.extend([star_main, star_small_1, star_small_2])

    return s3d.assembly("neon_sign_crescent_star", *parts)
