"""Harbor Rune Lighthouse Beacon 760x760x2100 mm."""
import sand3d as s3d

ROCK = ("rock", "#7C8084")
STEEL = ("steel", "#32363E")
RUNE = ("light", "#FFE45E")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cone("tower_base", 760, 1120, d2=460), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gallery_deck", 620, 60), *STEEL), z=1120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_post_f", 36, 620), *STEEL), x=220, z=1180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_post_b", 36, 620), *STEEL), x=-220, z=1180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_post_l", 36, 620), *STEEL), y=220, z=1180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_post_r", 36, 620), *STEEL), y=-220, z=1180))
        parts.append(s3d.at(s3d.material(s3d.cone("beacon_cap", 640, 300, d2=40), *STEEL), z=1800))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rune_crystal", 220, 420), *RUNE), z=1380))
    return s3d.assembly("dungeon_light_rune_beacon", *parts)
