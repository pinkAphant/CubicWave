"""Mesh carry bag of soccer training cones beside a classic pentagon soccer ball."""
import sand3d as s3d

LEATHER = ("leather", "#f6f6f2")
PANEL = ("leather", "#1e2024")
ORANGE = ("plastic", "#ff7b24")
BAG = ("fabric", "#2b3038")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("soccer_ball", 220), *LEATHER), x=-130, z=0))
        for i, (px, py) in enumerate([(-130, -96), (-190, -30), (-70, -30), (-160, 60), (-100, 60)]):
            parts.append(s3d.at(s3d.material(s3d.box(f"pentagon_{i}", 42, 12, 42), *PANEL), x=px, y=py, z=90, rx=25))
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cone_stack", 140, 120), *ORANGE), x=140, z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("cone_top", 140, 120, d2=24), *ORANGE), x=140, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mesh_bag", 220, 180), *BAG), x=140, y=140, z=0))
    return s3d.assembly("hobby_soccer_ball_cone_drill_set", *parts)
