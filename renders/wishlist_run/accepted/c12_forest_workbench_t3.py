"""Rust C12 forest skin workbench t3 seated at z=0: olive drab (#4b5d36) and dark oak (#5c3a21) tier-3 industrial workbench with vise, pegboard back, and overhead lamp. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OAK = ("oak", "#5c3a21")
OLIVE = ("painted_metal", "#4b5d36")
STEEL = ("steel", "#34383d")
LAMP = ("light", "#ffd866")


def build():
    parts = []
    for sx in (-725, 725):
        for sy in (-225, 225):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 50, 50, 860), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1450, 450, 30), *OAK), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1500, 500, 50), *OAK), z=860))
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 180, 180, 120), *OLIVE), x=-560, y=-290, z=910))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 180, 40, 100), *STEEL), x=-560, y=-390, z=930))
    parts.append(s3d.at(s3d.material(s3d.box("pegboard", 1400, 30, 600), *OLIVE), y=235, z=910))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_post", 30, 30, 500), *STEEL), x=600, y=200, z=910))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_arm", 30, 220, 30), *STEEL), x=600, y=100, z=1380))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_shade", 160, 160, 60), *LAMP), x=600, y=0, z=1340))
    return s3d.assembly("c12_forest_workbench_t3", *parts)
