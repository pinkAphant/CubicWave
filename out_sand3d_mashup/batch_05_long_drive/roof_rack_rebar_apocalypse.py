"""Makeshift wasteland roof cage welded from rusted steel rebar and corner gussets (1180x1120x215 mm)."""
import sand3d as s3d

REBAR = ("steel", "#6E432C")
PLATE = ("steel", "#4D3B32")


def build():
    parts = []
    for sx in (-540, 540):
        for sy in (-420, 420):
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}_{sy}", 42, 42, 10), *PLATE), x=sx, y=sy, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 16, 16, 102), *REBAR), x=sx, y=sy, z=10))
    # Rebar perimeter bars
    with s3d.facets(8):
        for rz in (105, 195):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rb_f_{rz}", 18, 1160), *REBAR), x=-580, y=-545, z=rz, ry=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rb_b_{rz}", 18, 1160), *REBAR), x=-580, y=545, z=rz, ry=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rb_l_{rz}", 18, 1100), *REBAR), x=-580, y=-550, z=rz, rx=-90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rb_r_{rz}", 18, 1100), *REBAR), x=580, y=-550, z=rz, rx=-90))
    # Diagonal reinforcement bars & gussets
    parts.append(s3d.at(s3d.material(s3d.box("diag_1", 1420, 14, 14), *REBAR), z=104, rz=42))
    parts.append(s3d.at(s3d.material(s3d.box("diag_2", 1420, 14, 14), *REBAR), z=104, rz=-42))
    for sx in (-545, 545):
        for sy in (-510, 510):
            parts.append(s3d.at(s3d.material(s3d.box(f"gus_{sx}_{sy}", 70, 70, 8), *PLATE), x=sx, y=sy, z=108))
    asm = s3d.assembly("roof_rack_rebar_apocalypse", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
