"""Philosopher's Crucible Furnace 620x620x980 mm seated at z=0: cylindrical rock refractory drum bound with brass bands, glowing gold-melt pot, and steel pouring lever (s3d.facets(10))."""
import sand3d as s3d

ROCK = ("rock", "#4E4C4A")
BRASS = ("brass", "#D8A84E")
GLOW = ("light", "#FFE048")
STEEL = ("steel", "#2C3038")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("crucible_drum", 520, 620), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("band_low", 530, 26), *BRASS), z=120))
        parts.append(s3d.at(s3d.material(s3d.torus("band_high", 530, 26), *BRASS), z=500))
        parts.append(s3d.at(s3d.material(s3d.cylinder("melt_pot", 340, 220), *GLOW), z=620))
        parts.append(s3d.at(s3d.material(s3d.dome("melt_crown", 340, 140), *GLOW), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("pour_lever", 30, 30, 320), *STEEL), x=290, z=420, ry=-20))
    return s3d.assembly("alchemy_philosopher_crucible", *parts)
