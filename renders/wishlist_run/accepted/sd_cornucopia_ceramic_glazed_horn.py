"""sd_cornucopia_ceramic_glazed_horn — 480x280x250 mm glossy ceramic cornucopia horn.

Fluted ceramic horn vessel (s3d.facets(10)) brimming with plastic pears,
pomegranates, and leaf sprigs.
"""
import math
import sand3d as s3d

CERAMIC = ("ceramic", "#D9C6A4")
PEAR = ("plastic", "#D97222")
POME = ("plastic", "#C43228")
LEAF = ("leaf", "#527A34")

# Horn axis runs along X: wide mouth at -X, tapered tip at +X.
# Profile as (radial, axial) pairs, revolved about Z then laid on its side.
PROFILE = [
    (0, -240), (62, -240), (96, -200), (118, -140), (128, -60),
    (120, 20), (96, 90), (58, 150), (24, 200), (0, 240),
]


def build():
    with s3d.facets(10):
        horn = s3d.revolve("ceramic_horn", s3d.poly(PROFILE))
    horn = s3d.at(horn, ry=90, z=128)
    horn = s3d.material(horn, *CERAMIC)

    # Brimming fruit heaped over the wide mouth, spilling toward -X.
    pears = []
    for i, (px, py, pz) in enumerate(((-150, -40, 150), (-120, 45, 160), (-185, 10, 140))):
        with s3d.facets(6):
            pear = s3d.sphere(f"pear_{i}", 74)
        pears.append(s3d.at(s3d.material(pear, *PEAR), x=px, y=py, z=pz))

    pomes = []
    for i, (px, py, pz) in enumerate(((-100, -10, 175), (-160, 55, 150), (-130, -60, 155))):
        with s3d.facets(6):
            pome = s3d.sphere(f"pomegranate_{i}", 66)
        pomes.append(s3d.at(s3d.material(pome, *POME), x=px, y=py, z=pz))

    sprigs = []
    for i, (px, py, pz, ang) in enumerate(((-140, 0, 205, 20), (-175, 30, 190, -25), (-110, -45, 195, 40))):
        sprig = s3d.box(f"leaf_sprig_{i}", 14, 60, 14)
        sprigs.append(s3d.at(s3d.material(sprig, *LEAF), x=px, y=py, z=pz, rz=ang))

    return s3d.assembly("sd_cornucopia_ceramic_glazed_horn", horn, *pears, *pomes, *sprigs)
