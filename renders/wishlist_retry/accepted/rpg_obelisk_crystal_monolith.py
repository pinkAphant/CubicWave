"""Crystal Monolith Waystone 850x850x2500 mm seated at z=0: mossy rock boulder collar cradling a tall hexagonal glass crystal spire with internal light core."""
import sand3d as s3d

ROCK = ("rock", "#6A7068")
GLASS = ("glass", "#68D8FF")
GLOW = ("light", "#A0F0FF")


def build():
    parts = []
    with s3d.facets(6):
        # 6-facet boulder collar seated at z=0
        collar = s3d.at(s3d.material(s3d.cone("boulder_collar", 850, 420, d2=520), *ROCK), z=0)
        parts.append(collar)
        # Tall hexagonal glass crystal spire (z=380..2500)
        spire = s3d.at(s3d.material(s3d.cone("crystal_spire", 420, 2120, d2=0), *GLASS), z=380)
        parts.append(spire)
        # Internal glowing light core visible through the glass
        core = s3d.at(s3d.material(s3d.cone("light_core", 180, 1500, d2=0), *GLOW), z=420)
        parts.append(core)
        # 3 cradling rock shards gripping the spire base
        for i, (sx, sy) in enumerate(((-260, -120), (260, -120), (0, 240))):
            shard = s3d.at(s3d.material(s3d.cone(f"cradle_shard_{i}", 200, 560, d2=0), *ROCK), x=sx, y=sy, z=200)
            parts.append(shard)
    return s3d.assembly("rpg_obelisk_crystal_monolith", *parts)
