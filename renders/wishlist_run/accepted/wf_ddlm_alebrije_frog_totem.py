"""Crowned tree-frog alebrije seated at z=0 (320x340x420mm)."""
import sand3d as s3d

GREEN = ("painted_metal", "#22B573")
GOLD = ("brass", "#D6A84A")
RED = ("painted_metal", "#D6342C")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"haunch_{sx}", 150), *GREEN), x=sx * 85, y=20, z=0))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"foot_{sx}", 90), *GOLD), x=sx * 95, y=-110, z=0))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"eye_{sx}", 60), *GOLD), x=sx * 55, y=-60, z=360))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"pupil_{sx}", 26), *RED), x=sx * 55, y=-85, z=375))
        parts.append(s3d.at(s3d.material(s3d.sphere("frog_body", 220), *GREEN), z=60))
        parts.append(s3d.at(s3d.material(s3d.sphere("frog_head", 170), *GREEN), y=-20, z=250))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crown_band", 150, 30), *GOLD), y=-20, z=390))
        for i in range(5):
            parts.append(s3d.at(s3d.material(s3d.cone(f"crown_spike_{i}", 30, 60, d2=8), *GOLD), x=-60 + i * 30, y=-20, z=420))
    return s3d.assembly("wf_ddlm_alebrije_frog_totem", *parts)
