"""Rust C12 crimson skin workbench t3 seated at z=0."""
import sand3d as s3d

BENCH = ("painted_metal", "#9e1b24")
FRAME = ("steel", "#2b2e33")
TOP = ("oak", "#8a623c")
VISE = ("painted_metal", "#46545c")
LAMP = ("light", "#ffd49a")


def build():
    parts = []
    for x in (-720, 720):
        for y in (-270, 270):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{x}_{y}", 60, 60, 820), *FRAME), x=x, y=y, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1500, 560, 40), *BENCH), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1600, 650, 60), *TOP), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("back_pegboard", 1560, 40, 620), *BENCH), y=305, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 180, 220, 120), *VISE), x=-620, y=-220, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 180, 50, 140), *VISE), x=-620, y=-350, z=880))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_stem", 24, 420), *FRAME), x=520, y=220, z=880))
        parts.append(s3d.at(s3d.material(s3d.cone("lamp_shade", 180, 110, d2=50), *LAMP), x=520, y=220, z=1230))
    return s3d.assembly("c12_crimson_workbench_t3", *parts)
