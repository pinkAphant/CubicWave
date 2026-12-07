"""Blacksmith salvage repair bench with horn anvil and quench bucket 1520x760x1120 mm."""
import sand3d as s3d

WOOD = ("walnut", "#6E4D34")
ANVIL = ("steel", "#303438")
IRON = ("brushed_steel", "#5C636A")
BUCKET = ("painted_metal", "#5A6B74")


def build():
    parts = []
    for sx in (-695, 695):
        for sy in (-315, 315):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 64, 64, 840), *IRON), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1410, 650, 34), *WOOD), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1520, 760, 56), *WOOD), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("anvil_base", 300, 180, 90), *ANVIL), x=140, z=896))
    parts.append(s3d.at(s3d.material(s3d.box("anvil_waist", 180, 120, 90), *ANVIL), x=140, z=986))
    parts.append(s3d.at(s3d.material(s3d.box("anvil_face", 380, 150, 76), *ANVIL), x=140, z=1076))
    parts.append(s3d.at(s3d.material(s3d.wedge("anvil_horn", 160, 120, 70), *ANVIL), x=-110, z=1076, rz=90))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("quench_bucket", 280, 320), *BUCKET), x=540, z=254))
    return s3d.assembly("repair_anvil_smith", *parts)
