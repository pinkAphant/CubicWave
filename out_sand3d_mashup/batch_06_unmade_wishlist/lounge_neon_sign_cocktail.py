"""Tabletop glowing neon martini glass lounge sign on weighted base (260x70x310 mm)."""
import sand3d as s3d

BASE = ("plastic", "#1E2024")
CYAN = ("light", "#38E8FF")
PINK = ("light", "#FF4AD8")
GREEN = ("light", "#6BFF59")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("neon_base", 180, 70, 24), *BASE), 4),
        s3d.at(s3d.material(s3d.box("glass_foot", 120, 14, 14), *CYAN), z=32),
        s3d.at(s3d.material(s3d.box("glass_stem", 14, 14, 110), *CYAN), z=46),
        s3d.at(s3d.material(s3d.box("rim_top", 210, 14, 14), *PINK), z=260),
        s3d.at(s3d.material(s3d.box("cone_l", 14, 14, 142), *PINK), x=-52, z=142, ry=42),
        s3d.at(s3d.material(s3d.box("cone_r", 14, 14, 142), *PINK), x=52, z=142, ry=-42),
    ]
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("neon_olive", 34), *GREEN), x=28, z=232))
    return s3d.assembly("lounge_neon_sign_cocktail", *parts)
