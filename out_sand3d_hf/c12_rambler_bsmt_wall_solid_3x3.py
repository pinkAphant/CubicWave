"""C12 3000x250x3000 poured basement retaining wall seated at z=0: lower 2840 mm cast concrete (#848582) stem wall with horizontal formwork tie-rod dimples cut 12 mm deep, dark rubber (#26282a) exterior damp-proofing skirt up to z=1500 mm on -Y face, top 160 mm pine (#c89d66) double rim sill plate with six hexagonal steel (#7e848a) anchor bolt nuts."""
import math

import sand3d as s3d

CONCRETE = ("concrete", "#848582")
RUBBER = ("rubber", "#26282a")
PINE = ("pine", "#c89d66")
STEEL = ("steel", "#7e848a")


def build():
    # Lower 2840 mm cast concrete stem wall with horizontal formwork tie-rod dimples cut 12 mm deep
    wall = s3d.material(s3d.box("bsmt_wall", 3000, 220, 2840), *CONCRETE)
    wall = s3d.cut(wall, *[s3d.at(s3d.box("dimple_cut", 2800, 36, 2800), y=-100, z=z)
                           for z in range(0, 2800, 200)])
    wall = s3d.cut(wall, *[s3d.at(s3d.box("dimple_cut", 2800, 36, 2800), y=100, z=z)
                           for z in range(0, 2800, 200)])

    # Dark rubber exterior damp-proofing skirt up to z=1500 mm on -Y face
    damp_skirt = s3d.material(s3d.at(s3d.box("damp_skirt", 3000, 50, 1500), y=-125), *RUBBER)

    # Top 160 mm pine double rim sill plate with six hexagonal steel anchor bolt nuts
    sill_plate = s3d.material(s3d.at(s3d.box("sill_plate", 3000, 250, 160), z=2840), *PINE)
    bolt_nuts = []
    for bx in (-1150, -450, 250, 950):
        for bz in (1320, 1520):
            nut = s3d.material(s3d.at(s3d.extrude("bolt_nut", s3d.polygon(6, 56), 24),
                                      x=bx, y=24, z=bz), *STEEL)
            bolt_nuts.append(nut)
    sill_plate = s3d.join(sill_plate, *bolt_nuts)

    return s3d.assembly("c12_rambler_bsmt_wall_solid_3x3", wall, damp_skirt, sill_plate)
