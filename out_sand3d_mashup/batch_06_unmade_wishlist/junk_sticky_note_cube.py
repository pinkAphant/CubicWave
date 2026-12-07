"""Pastel multi-layer sticky note cube with slightly curled top sheet (78x78x78 mm)."""
import sand3d as s3d

L1 = ("plastic", "#FFE169")
L2 = ("plastic", "#FF9EB5")
L3 = ("plastic", "#8CE0FF")
L4 = ("plastic", "#A8F0A8")


def build():
    parts = [
        s3d.material(s3d.box("notes_1", 76, 76, 19), *L4),
        s3d.at(s3d.material(s3d.box("notes_2", 76, 76, 19), *L3), z=19),
        s3d.at(s3d.material(s3d.box("notes_3", 76, 76, 19), *L2), z=38),
        s3d.at(s3d.material(s3d.box("notes_4", 76, 76, 19), *L1), z=57),
        s3d.at(s3d.material(s3d.box("top_curl", 76, 38, 2), *L1), y=-19, z=77, rx=-14),
    ]
    return s3d.assembly("junk_sticky_note_cube", *parts)
