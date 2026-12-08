"""Mossy Ancestral Face Monolith 860x620x1640 mm seated at z=0."""
import sand3d as s3d

ROCK = ("rock", "#727678")
MOSS = ("moss", "#467838")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.box("plinth", 860, 620, 120), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.box("monolith", 620, 420, 1520), *ROCK), z=120))
        parts.append(s3d.at(s3d.material(s3d.box("brow", 520, 120, 120), *ROCK), y=-220, z=1220))
        parts.append(s3d.at(s3d.material(s3d.box("nose", 120, 140, 260), *ROCK), y=-240, z=960))
        parts.append(s3d.at(s3d.material(s3d.box("eye_l", 110, 80, 90), *MOSS), x=-140, y=-220, z=1120))
        parts.append(s3d.at(s3d.material(s3d.box("eye_r", 110, 80, 90), *MOSS), x=140, y=-220, z=1120))
        parts.append(s3d.at(s3d.material(s3d.box("beard", 360, 100, 420), *MOSS), y=-230, z=420))
    return s3d.assembly("totem_ancestral_face_stone", *parts)
