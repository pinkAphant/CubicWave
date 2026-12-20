"""Rust C12 industrial skin repair bench seated at z=0: safety orange and dark slate heavy repair bench with anvil horn, tool rack, and clamped vise."""
import sand3d as s3d

ORANGE = ("painted_metal", "#F06418")
SLATE = ("painted_metal", "#2F353B")
STEEL = ("brushed_steel", "#9AA3AB")
BENCH_H = 860


def build():
    parts = []
    # Heavy bench frame: 4 legs + lower shelf + top slab
    for i, (lx, ly) in enumerate(((-320, -445), (320, -445), (-320, 445), (320, 445))):
        parts.append(s3d.at(s3d.material(s3d.box("bench_leg_%d" % i, 60, 60, BENCH_H - 60), *SLATE), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 640, 890, 30), *SLATE), z=200))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 700, 950, 60), *ORANGE), z=BENCH_H - 60))

    # Anvil horn on the top
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("anvil_base", 220, 120), *SLATE), x=-150, y=150, z=BENCH_H))
        parts.append(s3d.at(s3d.material(s3d.cone("anvil_horn", 160, 260, d2=20), *SLATE), x=-150, y=150, z=BENCH_H + 120, ry=90))

    # Vertical tool rack on the back edge
    parts.append(s3d.at(s3d.material(s3d.box("tool_rack", 620, 40, 500), *SLATE), y=455, z=BENCH_H))
    for i, tx in enumerate((-200, -60, 80, 220)):
        parts.append(s3d.at(s3d.material(s3d.box("rack_tool_%d" % i, 30, 30, 220), *STEEL), x=tx, y=430, z=BENCH_H + 120))

    # Clamped vise on the front corner
    parts.append(s3d.at(s3d.material(s3d.box("vise_body", 200, 160, 140), *SLATE), x=220, y=-320, z=BENCH_H))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("vise_screw", 40, 160), *STEEL), x=220, y=-400, z=BENCH_H + 70, rx=90))
    return s3d.assembly("c12_ind_repair_bench", *parts)
