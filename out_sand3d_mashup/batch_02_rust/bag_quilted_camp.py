"""Quilted olive camp sleeping bag with baffled ribs and zippered flap 960x2120x240 mm."""
import sand3d as s3d

BAG = ("fabric", "#4E6346")
LINER = ("fabric", "#C46B3B")
TRIM = ("plastic", "#2A2E30")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("bag_body", 920, 1960, 130), *BAG), y=-40, z=0))
    for ry in range(-820, 740, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"baffle_{ry}", 900, 160, 32), *BAG), y=ry, z=130))
    parts.append(s3d.at(s3d.material(s3d.box("folded_flap", 900, 260, 34), *LINER), y=640, z=130))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pillow_roll", 160, 860), *BAG), x=-430, y=880, z=110, ry=90))
    return s3d.assembly("bag_quilted_camp", *parts)
