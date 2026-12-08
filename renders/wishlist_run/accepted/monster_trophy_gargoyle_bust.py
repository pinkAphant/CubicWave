"""Weathered stone gargoyle bust on a plinth (620x540x1080mm)."""
import sand3d as s3d

ROCK = ("rock", "#6E7278")
MOSS = ("moss", "#4A7838")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.box("plinth_base", 620, 540, 120), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.box("plinth_cap", 520, 460, 80), *ROCK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bust_torso", 420, 380), *ROCK), z=200))
        parts.append(s3d.at(s3d.material(s3d.sphere("gargoyle_head", 300), *ROCK), z=560))
        parts.append(s3d.at(s3d.material(s3d.cone("horn_l", 90, 220, d2=20), *ROCK), x=-110, z=760, ry=-20))
        parts.append(s3d.at(s3d.material(s3d.cone("horn_r", 90, 220, d2=20), *ROCK), x=110, z=760, ry=20))
        parts.append(s3d.at(s3d.material(s3d.wedge("wing_l", 180, 120, 420), *ROCK), x=-220, z=320, ry=-15))
        parts.append(s3d.at(s3d.material(s3d.wedge("wing_r", 180, 120, 420), *ROCK), x=220, z=320, ry=15))
        parts.append(s3d.at(s3d.material(s3d.box("moss_crown", 260, 260, 40), *MOSS), z=840))
    return s3d.assembly("monster_trophy_gargoyle_bust", *parts)
