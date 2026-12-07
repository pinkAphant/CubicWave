"""kit_bowl_mixing_steel — brushed-steel mixing bowl with rubber foot and rolled lip."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4C9CE")
RUBBER = ("rubber", "#2B2D30")


def build():
    parts = []
    with s3d.facets(8):
        foot = s3d.at(s3d.tube("rubber_foot_ring", 140, 116, 12), z=0)
        parts.append(s3d.material(foot, *RUBBER))
        body = s3d.at(s3d.cone("flared_steel_body", 144, 108, d2=256), z=12)
        cavity = s3d.at(s3d.cone("steel_cavity_tool", 124, 98, d2=228), z=22)
        body = s3d.cut(body, cavity)
        parts.append(s3d.material(body, *STEEL))
    with s3d.facets(6):
        lip = s3d.at(s3d.torus("rolled_lip_ring", 248, 12), z=108)
        parts.append(s3d.material(lip, *STEEL))
    return s3d.assembly("kit_bowl_mixing_steel", *parts)
