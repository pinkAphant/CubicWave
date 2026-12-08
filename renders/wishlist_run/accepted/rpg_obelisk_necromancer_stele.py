"""Necromancer Bone Stele 940x760x2300 mm seated at z=0: dark obsidian jagged tablet,
twin skeletal horn brackets, and an eerie soul-fire brazier bowl at the base."""
import sand3d as s3d

ROCK = ("rock", "#22242C")
BONE = ("ceramic", "#D8D2C0")
FIRE = ("light", "#58FF42")


def build():
    parts = []
    with s3d.facets(8):
        plinth = s3d.chamfer(s3d.box("stele_plinth", 940, 760, 220), 20)
        parts.append(s3d.material(plinth, *ROCK))
        slab = s3d.at(s3d.chamfer(s3d.box("stele_slab", 560, 220, 1900), 30), z=220)
        parts.append(s3d.material(slab, *ROCK))
        crown = s3d.at(s3d.cone("stele_crown", 560, 180, d2=60), z=2120)
        parts.append(s3d.material(crown, *ROCK))
        for sx in (-1, 1):
            horn = s3d.at(s3d.cone("skeletal_horn", 120, 420, d2=20),
                          x=sx * 300, z=1700, ry=sx * 25)
            parts.append(s3d.material(horn, *BONE))
        bowl = s3d.at(s3d.cone("soul_brazier_bowl", 200, 160, d2=340), z=220)
        parts.append(s3d.material(bowl, *ROCK))
        flame = s3d.at(s3d.cone("soul_fire", 260, 300, d2=20), z=380)
        parts.append(s3d.material(flame, *FIRE))
    return s3d.assembly("rpg_obelisk_necromancer_stele", *parts)
