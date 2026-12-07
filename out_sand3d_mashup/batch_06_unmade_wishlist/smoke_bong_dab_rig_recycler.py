"""Compact glass recycler dab rig with curved uptake tube and quartz banger (115x115x240 mm)."""
import sand3d as s3d

GLASS = ("glass", "#EAF7FA")
AMBER = ("glass", "#F2994A")
QUARTZ = ("glass", "#F4FAFC")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("rig_foot", 92, 12), *AMBER))
        parts.append(s3d.at(s3d.material(s3d.cone("rig_chamber", 82, 86, 38), *GLASS), z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rig_neck", 28, 115), *GLASS), z=98))
        parts.append(s3d.at(s3d.material(s3d.torus("rig_mouth", 34, 8), *AMBER), z=210))
        parts.append(s3d.at(s3d.material(s3d.cylinder("banger_arm", 14, 42), *GLASS), x=28, z=56, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("quartz_bucket", 24, 32), *QUARTZ), x=68, z=56))
    return s3d.assembly("smoke_bong_dab_rig_recycler", *parts)
