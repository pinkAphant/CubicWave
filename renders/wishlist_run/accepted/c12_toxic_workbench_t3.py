"""Rust C12 toxic skin workbench t3 seated at z=0: acid green and corroded iron."""
import sand3d as s3d

IRON = ("steel", "#4A4E52")
ACID = ("painted_metal", "#65C728")
WOOD = ("pine", "#9A7B4F")
LAMP = ("light", "#D8FF66")


def build():
    parts = []
    for sx in (-335, 335):
        for sy in (-495, 495):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 860), *IRON), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 650, 980, 30), *IRON), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 750, 1100, 50), *WOOD), z=860))
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 180, 220, 120), *IRON), x=-260, y=-420, z=910))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 180, 60, 140), *ACID), x=-260, y=-540, z=910))
    parts.append(s3d.at(s3d.material(s3d.box("pegboard", 710, 30, 620), *ACID), y=520, z=910))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_stem", 24, 320), *IRON), x=280, y=420, z=910))
        parts.append(s3d.at(s3d.material(s3d.cone("lamp_shade", 220, 120, d2=60), *ACID), x=280, y=420, z=1230))
        parts.append(s3d.at(s3d.material(s3d.sphere("lamp_bulb", 60), *LAMP), x=280, y=420, z=1210))
    return s3d.assembly("c12_toxic_workbench_t3", *parts)
