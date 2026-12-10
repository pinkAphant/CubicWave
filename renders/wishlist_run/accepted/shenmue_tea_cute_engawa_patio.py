"""Cute raised bamboo engawa patio with stepping stone, low rail, and lantern."""
import sand3d as s3d

BAMBOO = ("oak", "#b5a167")
BRONZE = ("steel", "#4a3d2e")
STONE = ("rock", "#7d807b")
LANTERN = ("light", "#ffe49a")


def build():
    parts = []
    for i, sx in enumerate((-1, 1)):
        for j, sy in enumerate((-1, 1)):
            parts.append(s3d.at(s3d.material(s3d.box(f"deck_post_{i}_{j}", 90, 90, 220), *BRONZE), x=sx * 950, y=sy * 450, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("engawa_deck", 2200, 1200, 80), *BAMBOO), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("stepping_stone", 420, 360, 60), *STONE), x=-650, y=-780, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("low_rail_post_l", 70, 70, 420), *BRONZE), x=-1050, y=550, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("low_rail_post_r", 70, 70, 420), *BRONZE), x=1050, y=550, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("low_rail_bar", 2170, 60, 60), *BRONZE), y=550, z=660))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_base", 180, 80), *BRONZE), x=780, y=320, z=300))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_glow", 140, 180), *LANTERN), x=780, y=320, z=380))
        parts.append(s3d.at(s3d.material(s3d.cone("lantern_cap", 220, 100, d2=60), *BRONZE), x=780, y=320, z=560))
    return s3d.assembly("shenmue_tea_cute_engawa_patio", *parts)
