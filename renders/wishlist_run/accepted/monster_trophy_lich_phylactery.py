"""Lich Phylactery Shrine 480x480x1040 mm seated at z=0: dark rock jagged pedestal topped by a steel ribcage enclosing a hovering soul-gem."""
import sand3d as s3d

ROCK = ("rock", "#282A32")
STEEL = ("steel", "#383C44")
SOUL = ("light", "#68FF48")


def build():
    parts = []
    with s3d.facets(8):
        plinth = s3d.at(s3d.material(s3d.cylinder("shrine_plinth", 480, 120), *ROCK), z=0)
        ped = s3d.at(s3d.material(s3d.cone("shrine_pedestal", 340, 320, d2=220), *ROCK), z=120)
        parts += [plinth, ped]
        for i in range(6):
            rib = s3d.at(s3d.material(s3d.box(f"rib_{i}", 26, 26, 340), *STEEL),
                         x=0, y=110, z=440, ry=i * 60)
            parts.append(rib)
        gem = s3d.at(s3d.material(s3d.sphere("soul_gem", 150), *SOUL), z=520)
        parts.append(gem)
        crown = s3d.at(s3d.material(s3d.cone("shrine_crown", 220, 260, d2=40), *STEEL), z=780)
        parts.append(crown)
    return s3d.assembly("monster_trophy_lich_phylactery", *parts)
