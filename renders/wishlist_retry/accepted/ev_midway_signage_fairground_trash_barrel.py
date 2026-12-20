"""Stylized low-poly 55-gallon carnival drum with dome swing-flap lid."""
import sand3d as s3d

DRUM_GREEN = ("painted_metal", "#2E8848")
DRUM_STEEL = ("steel", "#3A4048")
LID_FLAP = ("painted_metal", "#48A860")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_body", 580, 940), *DRUM_GREEN), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("rim_top", 580, 24), *DRUM_STEEL), z=940))
        parts.append(s3d.at(s3d.material(s3d.dome("dome_lid", 580, 116), *LID_FLAP), z=964))
    return s3d.assembly("ev_midway_signage_fairground_trash_barrel", *parts)
