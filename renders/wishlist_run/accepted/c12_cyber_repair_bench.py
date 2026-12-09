"""Rust C12 cyber skin repair bench seated at z=0: electric violet and chrome heavy repair bench with anvil horn, tool rack, and clamped vise."""
import sand3d as s3d

VIOLET = ("painted_metal", "#7B2CBF")
CHROME = ("chrome", "#CFD4DA")
STEEL = ("steel", "#343A40")
WOOD = ("oak", "#8A5A33")
GLOW = ("light", "#B388FF")


def build():
    parts = []
    # Heavy violet bench frame with four legs
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"bench_leg_{sx}_{sy}", 64, 64, 820), *VIOLET), x=sx * 620, y=sy * 220, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bench_lower_shelf", 1240, 420, 36), *STEEL), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1400, 520, 56), *VIOLET), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top_chrome_trim", 1400, 24, 20), *CHROME), y=-260, z=856))

    # Anvil horn on left end of bench top
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.box("anvil_base", 260, 180, 120), *STEEL), x=-480, z=876))
        parts.append(s3d.at(s3d.material(s3d.box("anvil_face", 220, 150, 90), *CHROME), x=-480, z=996))
        parts.append(s3d.at(s3d.material(s3d.cone("anvil_horn", 110, 200, d2=20), *CHROME), x=-370, z=1041, ry=90))

    # Upright tool rack on right end
    parts.append(s3d.at(s3d.material(s3d.box("tool_rack_post", 60, 60, 520), *VIOLET), x=620, y=200, z=876))
    parts.append(s3d.at(s3d.material(s3d.box("tool_rack_board", 320, 30, 360), *WOOD), x=520, y=200, z=1020))
    for i in range(3):
        parts.append(s3d.at(s3d.material(s3d.box(f"tool_bar_{i}", 24, 24, 200), *CHROME), x=420 + i * 90, y=170, z=1100))

    # Clamped vise on front-right of bench top
    parts.append(s3d.at(s3d.material(s3d.box("vise_body", 180, 160, 120), *STEEL), x=420, y=-140, z=876))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 180, 40, 110), *CHROME), x=420, y=-240, z=886))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("vise_screw", 30, 120), *CHROME), x=420, y=-260, z=930, rx=90))

    # Glowing violet work lamp strip under front edge
    parts.append(s3d.at(s3d.material(s3d.box("work_lamp", 900, 20, 20), *GLOW), y=-250, z=800))
    return s3d.assembly("c12_cyber_repair_bench", *parts)
