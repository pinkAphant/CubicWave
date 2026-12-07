"""Raised timber pallet bunk bed with burlap mattress and pillow 1080x2140x420 mm."""
import sand3d as s3d

WOOD = ("pine", "#A27A4E")
BAG = ("fabric", "#8B785A")
PILLOW = ("fabric", "#D4CBB4")


def build():
    parts = []
    for py in (-780, 0, 780):
        parts.append(s3d.at(s3d.material(s3d.box(f"runner_{py}", 1080, 120, 130), *WOOD), y=py, z=0))
    for sx in (-440, -220, 0, 220, 440):
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_{sx}", 160, 2140, 36), *WOOD), x=sx, z=130))
    parts.append(s3d.at(s3d.material(s3d.box("mattress", 1000, 2020, 180), *BAG), z=166))
    parts.append(s3d.at(s3d.material(s3d.box("pillow", 620, 340, 100), *PILLOW), y=770, z=346))
    return s3d.assembly("bag_pallet_bunk", *parts)
