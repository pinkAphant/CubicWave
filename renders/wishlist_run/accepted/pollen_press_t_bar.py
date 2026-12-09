"""Machined `aluminium` (#9aa2aa) T-handle pollen press cylinder seated at z=0 with threaded endcap and crossbar lever."""
import sand3d as s3d

ALU = ("aluminium", "#9AA2AA")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("press_body", 42, 68), *ALU))
        parts.append(s3d.at(s3d.material(s3d.cylinder("end_cap", 42, 14), *STEEL), z=68))
        parts.append(s3d.at(s3d.material(s3d.cylinder("t_bar", 10, 42), *STEEL), x=-21, z=88, ry=90))
    return s3d.assembly("pollen_press_t_bar", *parts)
