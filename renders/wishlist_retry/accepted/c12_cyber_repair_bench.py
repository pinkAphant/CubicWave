"""Rust C12 cyber skin repair bench seated at z=0: electric violet and chrome heavy repair bench with anvil horn, tool rack, and clamped vise."""
import sand3d as s3d

VIOLET = ("painted_metal", "#7B2CBF")
CHROME = ("chrome", "#CFD4DA")
STEEL = ("steel", "#343A40")
DARK = ("painted_metal", "#22262C")


def build():
    parts = []
    # Heavy violet bench frame: 4 legs + lower shelf + top slab (top at z=900)
    for i, (lx, ly) in enumerate(((-310, -620), (310, -620), (-310, 620), (310, 620))):
        parts.append(s3d.at(s3d.material(s3d.box("bench_leg_%d" % i, 60, 60, 860), *VIOLET), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 620, 1240, 30), *DARK), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 700, 1400, 40), *VIOLET), z=860))
    parts.append(s3d.at(s3d.material(s3d.box("top_chrome_trim", 700, 1400, 12), *CHROME), z=896))

    # Rear tool rack with hanging tools
    parts.append(s3d.at(s3d.material(s3d.box("tool_rack_back", 620, 30, 420), *DARK), y=660, z=900))
    for i, tx in enumerate((-200, -60, 80, 220)):
        parts.append(s3d.at(s3d.material(s3d.box("rack_tool_%d" % i, 26, 26, 200), *CHROME), x=tx, y=640, z=1080))

    # Anvil with horn on the bench top
    parts.append(s3d.at(s3d.material(s3d.box("anvil_base", 260, 160, 60), *STEEL), x=-120, y=-100, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("anvil_body", 200, 130, 120), *STEEL), x=-120, y=-100, z=960))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("anvil_horn", 110, 180, d2=20), *STEEL), x=-20, y=-100, z=1020, ry=90))

    # Clamped vise on the front edge
    parts.append(s3d.at(s3d.material(s3d.box("vise_body", 160, 200, 120), *CHROME), x=220, y=-560, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 160, 40, 100), *DARK), x=220, y=-680, z=920))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("vise_screw", 30, 120), *CHROME), x=220, y=-620, z=960, rx=90))

    return s3d.assembly("c12_cyber_repair_bench", *parts)
