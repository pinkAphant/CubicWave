"""Hollow Oak Druid Shrine 1280x1180x1920 mm seated at z=0: gnarled bark split trunk with moss roof, stone bowl, and firefly orb."""
import sand3d as s3d

BARK = ("bark", "#5E4028")
MOSS = ("moss", "#4A7C3A")
STONE = ("rock", "#7A7C80")
GLOW = ("light", "#FFE45E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("root_plinth", 1280, 120), *STONE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("trunk_left", 340, 1620), *BARK), x=-420, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("trunk_right", 340, 1620), *BARK), x=420, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("trunk_back", 380, 1620), *BARK), y=340, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("canopy_moss", 1180, 300), *MOSS), z=1620))
        parts.append(s3d.at(s3d.material(s3d.cone("canopy_peak", 900, 300, d2=120), *MOSS), z=1920 - 300))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bowl_stem", 160, 420), *STONE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("stone_bowl", 220, 200, d2=420), *STONE), z=540))
        parts.append(s3d.at(s3d.material(s3d.sphere("firefly_orb", 180), *GLOW), z=740))
    return s3d.assembly("druid_hollow_oak_shrine", *parts)
