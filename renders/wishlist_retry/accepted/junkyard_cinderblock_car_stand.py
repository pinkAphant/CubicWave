"""Stacked concrete cinderblock car crib with timber pad."""
import sand3d as s3d

CONCRETE = ("concrete", "#787A74")
OAK = ("oak", "#A67848")


def build():
    parts = []
    with s3d.facets(8):
        for i in range(2):
            block = s3d.box(f"cinder_block_{i}", 420, 420, 190)
            block = s3d.cut(block, s3d.at(s3d.box(f"core_void_{i}", 220, 220, 200), x=-100, z=-5))
            block = s3d.cut(block, s3d.at(s3d.box(f"core_void_b_{i}", 220, 220, 200), x=100, z=-5))
            parts.append(s3d.at(s3d.material(block, *CONCRETE), z=i * 190))
        pad = s3d.extrude("oak_crib_pad", s3d.polygon(8, 420), 40)
        parts.append(s3d.at(s3d.material(pad, *OAK), z=380))
    return s3d.assembly("junkyard_cinderblock_car_stand", *parts)
