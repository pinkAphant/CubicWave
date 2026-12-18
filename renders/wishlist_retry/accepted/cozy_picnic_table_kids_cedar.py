"""Compact cedar A-frame outdoor picnic table with attached benches and umbrella hole."""
import sand3d as s3d

OAK = ("oak", "#b58352")
BIRCH = ("birch", "#e8dcc0")
STEEL = ("brushed_steel", "#a4abb2")


def build():
    parts = []
    # Twin A-frame steel legs at x=+-320
    for side, lx in [("left", -320), ("right", 320)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_front_{side}", 42, 42, 480), *STEEL), x=lx, y=-220, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_back_{side}", 42, 42, 480), *STEEL), x=lx, y=220, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"cross_beam_{side}", 42, 820, 42), *STEEL), x=lx, y=0, z=430))

    # 5 oak slatted tabletop planks (920 x 480 x 40 at z=470..510)
    for i in range(5):
        py = -192 + i * 96
        plank = s3d.material(s3d.box(f"top_plank_{i}", 920, 88, 40), *OAK)
        parts.append(s3d.at(plank, x=0, y=py, z=470))

    # Twin attached benches (920 x 220 x 40 at z=260..300)
    for side, by in [("front", -330), ("back", 330)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"bench_{side}", 920, 220, 40), *OAK), x=0, y=by, z=260))

    # Center birch umbrella hole collar at z=510..540
    with s3d.facets(8):
        collar = s3d.material(s3d.tube("umbrella_collar", 110, 76, 30), *BIRCH)
        parts.append(s3d.at(collar, x=0, y=0, z=510))

    return s3d.assembly("cozy_picnic_table_kids_cedar", *parts)
