"""Dwarven Crystal Miner Lantern 380x380x680 mm seated at z=0: octagonal brass caged frame with carry ring enclosing a glowing cyan crystal shard."""
import sand3d as s3d

BRASS = ("brass", "#D8A84E")
CYAN = ("light", "#58E8FF")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("lantern_foot", 220, 40), *BRASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_crown", 220, 40), *BRASS), z=420))
        parts.append(s3d.at(s3d.material(s3d.cone("lantern_cap", 240, 100, d2=60), *BRASS), z=460))
        parts.append(s3d.at(s3d.material(s3d.torus("carry_ring", 120, 20), *BRASS), z=620, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crystal_core", 110, 380), *CYAN), z=40))
    for i in range(8):
        parts.append(s3d.at(s3d.material(s3d.box(f"cage_bar_{i}", 18, 18, 380), *BRASS), x=95, z=40, rz=i * 45))
    return s3d.assembly("dungeon_light_dwarven_crystal_lamp", *parts)
