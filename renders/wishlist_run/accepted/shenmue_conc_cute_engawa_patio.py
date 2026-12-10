"""Postwar concrete and rust-red steel cute raised engawa patio deck."""
import sand3d as s3d

CONCRETE = ("concrete", "#9A9B97")
RUST = ("painted_metal", "#8F3D2E")
PINE = ("pine", "#B98A52")
LANTERN = ("ceramic", "#E8E2D0")
GLOW = ("light", "#FFD878")


def build():
    parts = []
    # Raw concrete base slab (450 x 2200 x 120)
    parts.append(s3d.at(s3d.material(s3d.box("patio_concrete_base", 450, 2200, 120), *CONCRETE), x=0, y=0, z=0))
    # Stepping stone on top
    parts.append(s3d.at(s3d.material(s3d.box("stepping_stone", 320, 360, 48), *CONCRETE), x=0, y=-760, z=120))
    # Raised wooden engawa deck planks
    for py in (-240, 120, 480, 840):
        parts.append(s3d.at(s3d.material(s3d.box(f"engawa_plank_{py}", 410, 320, 44), *PINE), x=0, y=py, z=120))
    # Low rust-red steel rail posts + top rail
    for py in (-960, -320, 320, 960):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_post_{py}", 36, 36, 420), *RUST), x=-195, y=py, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("rail_top_bar", 44, 2000, 36), *RUST), x=-195, y=0, z=504))
    # Ceramic lantern on corner post
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_body", 110, 160), *LANTERN), x=140, y=920, z=164))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_glow", 118, 72), *GLOW), x=140, y=920, z=208))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_cap", 130, 28), *RUST), x=140, y=920, z=324))

    return s3d.assembly("shenmue_conc_cute_engawa_patio", *parts)
