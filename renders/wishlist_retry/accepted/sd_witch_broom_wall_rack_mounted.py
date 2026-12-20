"""Horizontal wall-mounted flying broomstick with twin steel cradles."""
import sand3d as s3d

STEEL = ("steel", "#2D3138")
WALNUT = ("walnut", "#5C3A22")
BRASS = ("brass", "#D4A23E")
PINE = ("pine", "#C29B4E")


def build():
    parts = []
    with s3d.facets(10):
        for sx in (-320, 320):
            parts.append(s3d.at(s3d.material(s3d.box(f"wall_cradle_{sx}", 44, 180, 120), *STEEL), x=sx, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"cradle_arm_{sx}", 44, 120, 24), *STEEL), x=sx, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("broom_handle", 36, 1250), *WALNUT), x=-625, z=162, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_collar", 56, 48), *BRASS), x=220, z=162, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cone("straw_tail", 120, 380, d2=32), *PINE), x=268, z=162, ry=90))
    return s3d.assembly("sd_witch_broom_wall_rack_mounted", *parts)
