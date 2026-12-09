"""Harbor Rune Lighthouse Beacon 760x760x2100 mm seated at z=0."""
import sand3d as s3d

ROCK_MAT = ('rock', '#7C8084')
STEEL_MAT = ('steel', '#32363E')
RUNE_MAT = ('light', '#FFE45E')


def build():
    parts = []
    with s3d.facets(10):
        base = s3d.cone("beacon_stone_base", 760, 1200, d2=420)
        gallery = s3d.at(s3d.cylinder("lantern_gallery", 560, 60), z=1200)
        roof = s3d.at(s3d.cone("beacon_roof", 520, 220, d2=60), z=1880)
        crystal = s3d.at(s3d.cylinder("rune_crystal", 260, 420), z=1260)
        parts.extend([s3d.material(base, *ROCK_MAT), s3d.material(gallery, *STEEL_MAT), s3d.material(roof, *STEEL_MAT), s3d.material(crystal, *RUNE_MAT)])
    return s3d.assembly("dungeon_light_rune_beacon", *parts)
