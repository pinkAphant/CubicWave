"""Bioluminescent Cavern Rock 880x820x920 mm seated at z=0: damp rock boulder topped with moss and glowing teal cave fungi."""
import sand3d as s3d

ROCK = ("rock", "#52585C")
MOSS = ("moss", "#3A6E42")
GLOW = ("light", "#48FFC8")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("boulder_main", 620, 420), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("boulder_crown", 480), *ROCK), z=340))
        parts.append(s3d.at(s3d.material(s3d.sphere("moss_cap", 420), *MOSS), z=560))
        for i, (mx, my, mh) in enumerate([(-140, -60, 260), (120, 40, 320), (0, 120, 220), (60, -130, 200)]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fungus_stem_{i}", 48, mh), *MOSS), x=mx, y=my, z=620))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"fungus_cap_{i}", 150), *GLOW), x=mx, y=my, z=620 + mh))
    return s3d.assembly("crystal_node_mushroom_rock", *parts)
