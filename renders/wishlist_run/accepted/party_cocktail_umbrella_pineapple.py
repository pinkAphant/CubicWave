"""Hollowed pineapple party drink with paper umbrellas seated at z=0."""
import sand3d as s3d

DIAMETER = 180
HEIGHT = 280
YELLOW = ("plastic", "#eab308")
LEAF = ("plastic", "#15803d")
PINK = ("fabric", "#ec4899")
STRAW = ("plastic", "#f8fafc")


def build():
    with s3d.facets(8):
        body = s3d.at(s3d.material(s3d.cylinder("pineapple_vessel", DIAMETER, 190), *YELLOW), z=0)
        cavity = s3d.at(s3d.cylinder("pineapple_cavity", 148, 170), z=24)
        body = s3d.cut(body, cavity)
        parts = [body]
        for i, (x, y) in enumerate(((-45, -45), (0, -55), (45, -45), (-55, 0), (55, 0), (-45, 45), (0, 55), (45, 45))):
            parts.append(s3d.at(s3d.material(s3d.box(f"pineapple_rind_tile_{i}", 24, 24, 24), *YELLOW), x=x, y=y, z=75))
        for i, (x, y, h) in enumerate(((-35, 0, 90), (0, -35, 105), (35, 0, 90), (0, 35, 105), (0, 0, 120))):
            parts.append(s3d.at(s3d.material(s3d.cone(f"spiky_leaf_{i}", 30, h, d2=8), *LEAF), x=x, y=y, z=160))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bendy_straw", 12, 120), *STRAW), x=35, y=20, z=160))
        parts.append(s3d.at(s3d.material(s3d.cylinder("umbrella_stem_1", 10, 120), *STRAW), x=-35, y=-20, z=160))
        parts.append(s3d.at(s3d.material(s3d.cone("umbrella_canopy_1", 100, 40, d2=12), *PINK), x=-35, y=-20, z=240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("umbrella_stem_2", 10, 100), *STRAW), x=20, y=35, z=160))
        parts.append(s3d.at(s3d.material(s3d.cone("umbrella_canopy_2", 80, 32, d2=10), *PINK), x=20, y=35, z=248))
    return s3d.assembly("party_cocktail_umbrella_pineapple", *parts)
