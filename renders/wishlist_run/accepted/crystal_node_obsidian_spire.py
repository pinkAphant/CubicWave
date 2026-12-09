"""Obsidian Glass Shard Spire 760x760x1520 mm seated at z=0."""
import sand3d as s3d

ROCK = ("rock", "#323034")
OBSIDIAN = ("glass", "#1C1C24")


def build():
    parts = []
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("spire_base", 760, 220), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("spire_core", 420, 1300, d2=40), *OBSIDIAN), z=220))
        for i, (sx, sy) in enumerate([(-220, -120), (220, -120), (0, 220)]):
            parts.append(s3d.at(s3d.material(s3d.cone(f"spire_blade_{i}", 220, 900, d2=20), *OBSIDIAN), x=sx, y=sy, z=220, rz=i * 40))
    return s3d.assembly("crystal_node_obsidian_spire", *parts)
