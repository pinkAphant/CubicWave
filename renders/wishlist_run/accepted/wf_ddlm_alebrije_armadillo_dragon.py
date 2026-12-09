"""Armored armadillo-dragon alebrije seated at z=0."""
import sand3d as s3d

GOLD = ("painted_metal", "#F5C518")
CRIMSON = ("painted_metal", "#C92424")
TEAL = ("painted_metal", "#1F7A70")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"front_leg_{sx}", 56, 140), *GOLD), x=sx * 90, y=-120, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rear_leg_{sx}", 64, 140), *GOLD), x=sx * 95, y=110, z=0))
            parts.append(s3d.at(s3d.material(s3d.cone(f"dragon_horn_{sx}", 34, 110, d2=10), *CRIMSON), x=sx * 48, y=-190, z=290, rx=-20))
        parts.append(s3d.at(s3d.material(s3d.sphere("armadillo_body", 260), *GOLD), y=20, z=110))
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.torus(f"shell_band_{i}", 260, 24), *CRIMSON), y=-60 + i * 60, z=110, rx=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("dragon_head", 150), *TEAL), y=-190, z=210))
        parts.append(s3d.at(s3d.material(s3d.cone("dragon_snout", 90, 90, d2=30), *CRIMSON), y=-250, z=250, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cone("spiked_tail", 70, 180, d2=10), *BRASS), y=150, z=180, rx=-55))
    return s3d.assembly("wf_ddlm_alebrije_armadillo_dragon", *parts)
