"""Carved limestone plaza bench with skull reliefs seated at z=0."""
import sand3d as s3d

STONE = ("concrete", "#9E988C")
DARK = ("concrete", "#706B62")


def build():
    parts = []
    for sx in (-520, 520):
        parts.append(s3d.at(s3d.material(s3d.box(f"skull_pier_{sx}", 220, 420, 380), *STONE), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"skull_jaw_{sx}", 180, 320, 80), *DARK), x=sx, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("seat_slab", 1400, 480, 80), *STONE), z=440))
    return s3d.assembly("wf_ddlm_stone_skull_bench", *parts)
