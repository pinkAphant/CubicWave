"""Framed industrial chainlink perimeter fence panel with tension rails 2600x140x2400 mm."""
import sand3d as s3d

POST = ("steel", "#4A5056")
MESH = ("brushed_steel", "#788088")
WIRE = ("chrome", "#AEB6BE")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("post_l", 80, 80, 2400), *POST), x=-1260, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("post_r", 80, 80, 2400), *POST), x=1260, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rail_bot", 2520, 56, 56), *POST), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("rail_mid", 2520, 56, 56), *POST), z=1200))
    parts.append(s3d.at(s3d.material(s3d.box("rail_top", 2520, 56, 56), *POST), z=2344))
    for mx in range(-1080, 1160, 220):
        parts.append(s3d.at(s3d.material(s3d.box(f"mesh_v_{mx}", 18, 18, 2260), *MESH), x=mx, z=100))
    for mz in range(360, 2160, 360):
        parts.append(s3d.at(s3d.material(s3d.box(f"mesh_h_{mz}", 2440, 18, 18), *MESH), z=mz))
    return s3d.assembly("wall_chainlink_fence", *parts)
