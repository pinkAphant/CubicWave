"""Ballast truss base: concrete forklift-pocket block with a 4-pin box-truss receiver spigot."""
import sand3d as s3d

CONCRETE = ("concrete", "#868886")
STEEL = ("steel", "#3C4248")


def build():
    parts = []
    block = s3d.chamfer(s3d.box("ballast_block", 1050, 1050, 300), 20)
    for sx in (-1, 1):
        block = s3d.cut(block, s3d.at(s3d.box("fork_pocket", 120, 1070, 120), x=sx * 260, z=90))
    parts.append(s3d.material(block, *CONCRETE))
    with s3d.facets(12):
        parts.append(s3d.material(s3d.at(s3d.cylinder("receiver_spigot", 220, 420), z=300), *STEEL))
        for i, z in enumerate((340, 420, 500, 580)):
            parts.append(s3d.material(s3d.at(s3d.cylinder(f"pin_{i}", 260, 24), z=z), *STEEL))
    return s3d.assembly("ev_truss_rig_ballast_truss_base", *parts)
