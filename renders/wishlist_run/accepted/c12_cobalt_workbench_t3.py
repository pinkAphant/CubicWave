"""Rust C12 cobalt skin workbench t3 seated at z=0."""
import sand3d as s3d

BENCH = ("painted_metal", "#1E4FA3")
STEEL = ("steel", "#8A929A")
WOOD = ("pine", "#B88C5A")
LAMP = ("light", "#FFE299")


def build():
    parts = []
    for x in (-720, 720):
        for y in (-220, 220):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{x}_{y}", 60, 60, 820), *STEEL), x=x, y=y, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1500, 500, 40), *WOOD), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1600, 600, 60), *BENCH), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 180, 220, 120), *STEEL), x=-620, y=-220, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 180, 60, 140), *STEEL), x=-620, y=-360, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("pegboard", 1500, 40, 600), *BENCH), y=280, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_arm", 40, 40, 400), *STEEL), x=600, y=200, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_head", 220, 120, 60), *LAMP), x=520, y=120, z=1240))
    return s3d.assembly("c12_cobalt_workbench_t3", *parts)
