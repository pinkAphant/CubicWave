"""Solid rear axle with pumpkin differential seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#383C42")
RED = ("painted_metal", "#C83428")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("diff_pumpkin", 360, 420), *STEEL), x=-210, z=180, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("diff_cover", 320, 36), *RED), x=-246, z=180, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("axle_tube_l", 90, 520), *STEEL), x=-220, z=180, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("axle_tube_r", 90, 520), *STEEL), x=740, z=180, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub_l", 140, 60), *STEEL), x=-740, z=180, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub_r", 140, 60), *STEEL), x=680, z=180, ry=90))
    return s3d.assembly("part_rear_axle_differential", *parts)
