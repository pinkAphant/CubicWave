"""Clip-on pocket pod vape with carabiner clip and rubber dust cap."""
import sand3d as s3d

OLIVE = ("plastic", "#485842")
STEEL = ("steel", "#3c4147")
RUBBER = ("rubber", "#242629")
AMBER = ("light", "#ffaa2b")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_body", 22, 76), *OLIVE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mouthpiece_cap", 18, 18), *RUBBER), z=76))
        parts.append(s3d.at(s3d.material(s3d.cylinder("status_dot", 8, 10), *AMBER), y=-10, z=58, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("carabiner_clip", 10, 10, 68), *STEEL), x=12, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("clip_bridge", 10, 10, 10), *STEEL), x=12, z=80))
    return s3d.assembly("vape_pen_lanyard_clip", *parts)
