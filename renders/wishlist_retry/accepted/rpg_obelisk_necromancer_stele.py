"""Necromancer Bone Stele 940x760x2300 mm: obsidian tablet, skeletal horns, soul-fire brazier."""
import sand3d as s3d

OBSIDIAN = ("rock", "#22242C")
BONE = ("rock", "#D8D2C0")
SOULFIRE = ("light", "#58FF42")


def build():
    parts = []
    with s3d.facets(8):
        plinth = s3d.chamfer(s3d.box("stele_plinth", 940, 760, 180), 20)
        parts.append(s3d.material(plinth, *OBSIDIAN))
        tablet = s3d.at(s3d.chamfer(s3d.box("stele_tablet", 620, 220, 2120), 30), z=180)
        parts.append(s3d.material(tablet, *OBSIDIAN))
        # twin skeletal horn brackets curving up from the tablet shoulders
        for sx in (-1, 1):
            horn = s3d.wire("skeletal_horn_%d" % sx,
                           [(sx * 250, 0, 1700), (sx * 420, 0, 1900),
                            (sx * 470, 0, 2150), (sx * 400, 0, 2300)], 60)
            parts.append(s3d.material(horn, *BONE))
        # eerie soul-fire brazier bowl at the base front
        bowl = s3d.at(s3d.cone("soulfire_bowl", 260, 160, d2=340), y=-300, z=180)
        parts.append(s3d.material(bowl, *BONE))
        flame = s3d.at(s3d.cone("soulfire_flame", 200, 260, d2=20), y=-300, z=300)
        parts.append(s3d.material(flame, *SOULFIRE))
    return s3d.assembly("rpg_obelisk_necromancer_stele", *parts)
