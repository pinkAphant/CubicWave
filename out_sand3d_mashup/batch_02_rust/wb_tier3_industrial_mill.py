"""Rust Tier 3 heavy industrial CNC/mill workbench with drill column and control box 1740x860x1840 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#44545E")
STEEL = ("steel", "#34393E")
CHROME = ("chrome", "#B8C0C8")
SCREEN = ("light", "#48F078")
WARN = ("painted_metal", "#D6A028")


def build():
    parts = []
    for sx in (-800, 800):
        for sy in (-360, 360):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 74, 74, 840), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1620, 740, 36), *STEEL), z=240))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1740, 860, 60), *STEEL), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_l", 520, 760, 840), *BODY), x=-590, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("mill_col", 260, 260, 920), *BODY), x=280, y=160, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("mill_head", 320, 480, 240), *WARN), x=280, y=40, z=1580))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("spindle", 110, 260), *CHROME), x=280, y=-120, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("cnc_ctrl", 340, 120, 320), *STEEL), x=-380, y=180, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("cnc_screen", 240, 20, 180), *SCREEN), x=-380, y=116, z=980))
    return s3d.assembly("wb_tier3_industrial_mill", *parts)
