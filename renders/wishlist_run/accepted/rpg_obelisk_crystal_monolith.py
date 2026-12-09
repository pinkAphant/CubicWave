"""Crystal Monolith Waystone 850x850x2500 mm seated at z=0: mossy rock boulder collar cradling a tall hexagonal glass crystal spire with internal light core."""
import sand3d as s3d

ROCK = ("rock", "#6A7068")
MOSS = ("moss", "#4E7A42")
CRYSTAL = ("glass", "#68D8FF")
CORE = ("light", "#A0F0FF")


def build():
    parts = []
    with s3d.facets(6):
        # 6-facet boulder collar seated at z=0
        collar = s3d.at(s3d.material(s3d.cone("boulder_collar", 850, 420, d2=520), *ROCK), z=0)
        parts.append(collar)
        # mossy rock shelf on collar top
        shelf = s3d.at(s3d.material(s3d.cylinder("moss_shelf", 540, 60), *MOSS), z=420)
        parts.append(shelf)
        # tall hexagonal glass crystal spire (z=480..2500)
        spire = s3d.at(s3d.material(s3d.cone("crystal_spire", 420, 2020, d2=40), *CRYSTAL), z=480)
        parts.append(spire)
        # glowing inner core visible through the glass
        core = s3d.at(s3d.material(s3d.cone("light_core", 180, 1700, d2=20), *CORE), z=520)
        parts.append(core)
    return s3d.assembly("rpg_obelisk_crystal_monolith", *parts)
