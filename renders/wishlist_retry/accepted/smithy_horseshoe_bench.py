"""Farrier Horseshoe & Hammer Bench 1140x580x840 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#704A2C")
STEEL = ("steel", "#3A4048")
IRON = ("steel", "#2A2E34")


def build():
    parts = []
    for sx in (-500, 500):
        for sy in (-220, 220):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 74, 74, 740), *OAK), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 980, 420, 36), *OAK), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1140, 580, 64), *OAK), z=740))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 140, 120, 120), *STEEL), x=-420, y=-220, z=680))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hammer_handle", 32, 320), *OAK), x=60, y=-40, z=804, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hammer_head", 76, 130), *STEEL), x=340, y=-40, z=802))
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.torus(f"shoe_{i}", 150, 22), *IRON), x=-180 + i * 120, y=120, z=804 + i * 4))
    return s3d.assembly("smithy_horseshoe_bench", *parts)
