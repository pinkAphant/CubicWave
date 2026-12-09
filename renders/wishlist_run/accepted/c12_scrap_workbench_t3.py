"""Rust C12 scrap skin workbench t3 seated at z=0: rusted sheet-metal (#7a4326) and welded rebar (#3d3f42) tier-3 industrial workbench with vise, pegboard back, and overhead lamp. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

RUST = ("steel", "#7a4326")
REBAR = ("steel", "#3d3f42")
VISE = ("painted_metal", "#4a525a")
LAMP = ("light", "#ffe299")


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"rebar_leg_{sx}_{sy}", 40, 40, 860), *REBAR), x=sx * 740, y=sy * 240, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1500, 500, 30), *RUST), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1600, 600, 50), *RUST), z=860))
    parts.append(s3d.at(s3d.material(s3d.box("pegboard_back", 1560, 30, 700), *REBAR), y=285, z=910))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("vise_body", 120, 180), *VISE), x=-560, y=-180, z=910))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_stem", 24, 420), *REBAR), x=620, y=220, z=910))
        parts.append(s3d.at(s3d.material(s3d.cone("lamp_shade", 200, 120, d2=60), *LAMP), x=620, y=220, z=1330))
    return s3d.assembly("c12_scrap_workbench_t3", *parts)
