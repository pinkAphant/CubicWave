"""Three aerodynamic flying rings and frisbee discs stacked beside a mesh bag (340x340x45 mm)."""
import sand3d as s3d

RED = ("plastic", "#FF595E")
YEL = ("plastic", "#FFCA3A")
BLU = ("plastic", "#38B6FF")
BAG = ("fabric", "#23262C")


def build():
    parts = []
    with s3d.facets(12):
        # Three stacked flying rings/discs
        for i, (mat, d, h) in enumerate(((RED, 220, 18), (YEL, 190, 18), (BLU, 160, 18))):
            parts.append(s3d.at(s3d.material(s3d.tube(f"throw_ring_{i}", d, d - 44, h), *mat), x=-60, y=0, z=i * 18))
        # Mesh carry pouch
        parts.append(s3d.at(s3d.material(s3d.box("mesh_pouch", 110, 110, 45), *BAG), x=115, y=0, z=0))
    return s3d.assembly("hobby_boomerang_throw_ring_set", *parts)
