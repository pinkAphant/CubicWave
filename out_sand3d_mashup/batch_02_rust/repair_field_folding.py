"""Collapsible field repair bench with cross-braced aluminum legs 1360x680x900 mm."""
import sand3d as s3d

TOP = ("birch", "#BEA074")
FRAME = ("aluminium", "#9CA4AC")
VISE = ("steel", "#3E4349")
TRIM = ("plastic", "#2A2E33")


def build():
    parts = []
    for sx in (-615, 615):
        for sy in (-275, 275):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 64, 64, 840), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1250, 570, 34), *TOP), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1360, 680, 56), *TOP), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 180, 220, 120), *VISE), x=-520, y=-250, z=896))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 180, 56, 130), *VISE), x=-520, y=-380, z=906))
    return s3d.assembly("repair_field_folding", *parts)
