"""Arcane Rune-Forging Hearth 1180x920x1460 mm seated at z=0: basalt hearth ringed with brass rune plates and glowing blue arcane fire."""
import sand3d as s3d

ROCK = ("rock", "#3C3E46")
BRASS = ("brass", "#D8A84E")
ARCANE = ("light", "#48D8FF")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hearth_plinth", 1180, 120), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hearth_bowl", 920, 260), *ROCK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("arcane_fire", 560, 420), *ARCANE), z=380))
        parts.append(s3d.at(s3d.material(s3d.cone("fire_crown", 420, 660, d2=60), *ARCANE), z=800))
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.box(f"rune_plate_{i}", 140, 40, 220), *BRASS), y=-440, x=-300 + i * 120, z=140))
    return s3d.assembly("smithy_rune_forging_hearth", *parts)
