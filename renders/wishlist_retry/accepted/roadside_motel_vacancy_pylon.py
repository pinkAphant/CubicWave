"""Atomic-era motel VACANCY neon pylon on twin steel poles (1480x480x3400mm)."""
import sand3d as s3d

TEAL = ("painted_metal", "#248288")
STEEL = ("steel", "#CFD6DC")
NEON_PINK = ("light", "#FF428A")
NEON_YEL = ("light", "#FFE45E")
CONCRETE = ("concrete", "#9AA0A6")


def build():
    parts = []
    # Twin steel poles with concrete footings
    with s3d.facets(8):
        for sx in (-480, 480):
            parts.append(s3d.at(s3d.material(s3d.box(f"footing_{sx}", 220, 220, 120), *CONCRETE), x=sx, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pole_{sx}", 64, 2280), *STEEL), x=sx, z=120))

    # Boomerang sign body
    parts.append(s3d.at(s3d.material(s3d.box("boomerang_sign_body", 1480, 120, 1000), *TEAL), z=2400))
    parts.append(s3d.at(s3d.material(s3d.box("sign_neon_pink", 1340, 24, 260), *NEON_PINK), y=-66, z=3060))
    parts.append(s3d.at(s3d.material(s3d.box("sign_neon_yel", 1340, 24, 260), *NEON_YEL), y=-66, z=2660))
    parts.append(s3d.at(s3d.material(s3d.box("sign_neon_pink_f", 1340, 24, 260), *NEON_PINK), y=66, z=3060))
    parts.append(s3d.at(s3d.material(s3d.box("sign_neon_yel_f", 1340, 24, 260), *NEON_YEL), y=66, z=2660))

    return s3d.assembly("roadside_motel_vacancy_pylon", *parts)
