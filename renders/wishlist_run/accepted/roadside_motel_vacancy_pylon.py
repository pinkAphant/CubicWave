"""Atomic-era motel VACANCY neon pylon with boomerang sign."""
import sand3d as s3d

TEAL = ("painted_metal", "#248288")
STEEL = ("steel", "#CFD6DC")
NEON_PINK = ("light", "#FF428A")
NEON_GOLD = ("light", "#FFE45E")
CHROME = ("chrome", "#D8E0E6")


def build():
    parts = []
    # Twin steel poles seated at z=0
    for side, px in [("left", -420), ("right", 420)]:
        with s3d.facets(8):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"steel_pole_{side}", 64, 2200), *STEEL), x=px, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pole_base_{side}", 140, 40), *STEEL), x=px, z=0))

    # Boomerang teal sign body (1480 x 180 x 1200)
    parts.append(s3d.at(s3d.material(s3d.box("boomerang_sign_body", 1480, 180, 1200), *TEAL), z=2200))
    parts.append(s3d.at(s3d.material(s3d.box("sign_top_trim", 1500, 200, 40), *CHROME), z=3360))

    # Neon pink VACANCY panel + gold accent bars
    parts.append(s3d.at(s3d.material(s3d.box("neon_pink_panel", 1280, 24, 320), *NEON_PINK), y=-96, z=2880))
    parts.append(s3d.at(s3d.material(s3d.box("neon_gold_bar_1", 1180, 24, 90), *NEON_GOLD), y=-96, z=2520))
    parts.append(s3d.at(s3d.material(s3d.box("neon_gold_bar_2", 1180, 24, 90), *NEON_GOLD), y=-96, z=2340))

    return s3d.assembly("roadside_motel_vacancy_pylon", *parts)
