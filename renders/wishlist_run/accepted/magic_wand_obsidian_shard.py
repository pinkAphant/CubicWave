"""Obsidian Shard Wand 96x84x430 mm: jagged dark rock handle, brass wire wraps, glowing blood-shard tip."""
import sand3d as s3d

ROCK = ("rock", "#22242C")
BRASS = ("brass", "#C89844")
BLOOD = ("light", "#FF3858")


def build():
    with s3d.facets(6):
        grip = s3d.at(s3d.material(s3d.cylinder("obsidian_grip", 34, 240), *ROCK), z=0)
        grip = s3d.chamfer(grip, 6)
        parts = [grip]
        for i, wz in enumerate((48, 112, 176)):
            wrap = s3d.at(s3d.material(s3d.torus(f"brass_wrap_{i}", 38, 10), *BRASS), z=wz)
            parts.append(wrap)
        collar = s3d.at(s3d.material(s3d.cone("shard_collar", 44, 40, d2=24), *ROCK), z=240)
        parts.append(collar)
        shard = s3d.at(s3d.material(s3d.cone("blood_shard", 34, 150, d2=0), *BLOOD), z=280)
        parts.append(shard)
    return s3d.assembly("magic_wand_obsidian_shard", *parts)
