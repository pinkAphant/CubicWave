"""Rust C12 arctic skin workbench t3 seated at z=0: frost white and ice blue tier-3 industrial workbench with vise, pegboard back, and overhead lamp."""
import sand3d as s3d

STEEL = ("brushed_steel", "#9ea7b0")
BENCH = ("painted_metal", "#dce4ec")
ICE = ("painted_metal", "#5fa8d3")
VISE = ("painted_metal", "#384858")
LAMP = ("light", "#e8f4ff")


def build():
    parts = []
    for x in (-720, 720):
        for y in (-250, 250):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{x}_{y}", 60, 60, 860), *STEEL), x=x, y=y, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1500, 500, 40), *BENCH), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1600, 600, 60), *BENCH), z=860))
    parts.append(s3d.at(s3d.material(s3d.box("back_ledge", 1600, 40, 400), *ICE), y=280, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("pegboard", 1500, 30, 700), *ICE), y=270, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 200, 200, 120), *VISE), x=-600, y=-150, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 200, 60, 160), *VISE), x=-600, y=-260, z=920))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_post", 40, 500), *STEEL), x=600, y=200, z=920))
        parts.append(s3d.at(s3d.material(s3d.cone("lamp_shade", 240, 140, 60), *LAMP), x=600, y=200, z=1320))
    return s3d.assembly("c12_arctic_workbench_t3", *parts)
