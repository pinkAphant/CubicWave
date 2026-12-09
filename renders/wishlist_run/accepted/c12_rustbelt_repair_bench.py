"""Rust C12 rustbelt skin repair bench seated at z=0: flaking oxide (#8b3a2b) and galvanized steel (#9aa2a8) heavy repair bench with anvil horn, tool rack, and clamped vise. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OXIDE = ("painted_metal", "#8B3A2B")
GALV = ("brushed_steel", "#9AA2A8")
DARK = ("steel", "#34383D")
BIRCH = ("birch", "#C89B62")


def build():
    parts = []
    # heavy bench legs + lower shelf
    for sx in (-620, 620):
        for sy in (-220, 220):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 70, 70, 820), *DARK), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1300, 480, 40), *OXIDE), z=220))
    # thick birch top
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1400, 560, 60), *BIRCH), z=820))
    # anvil horn: base + waist + face + horn cone
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.box("anvil_base", 340, 200, 120), *DARK), x=-380, y=40, z=880))
        parts.append(s3d.at(s3d.material(s3d.box("anvil_waist", 200, 130, 120), *DARK), x=-380, y=40, z=1000))
        parts.append(s3d.at(s3d.material(s3d.box("anvil_face", 300, 170, 110), *DARK), x=-380, y=40, z=1120))
        parts.append(s3d.at(s3d.material(s3d.cone("anvil_horn", 150, 260, d2=20), *DARK), x=-180, y=40, z=1175, ry=90))
    # clamped vise on the right end
    parts.append(s3d.at(s3d.material(s3d.box("vise_body", 200, 240, 160), *GALV), x=560, y=-120, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 200, 60, 120), *DARK), x=560, y=-270, z=900))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("vise_screw", 36, 160), *DARK), x=560, y=-300, z=960, rx=90))
    # upright tool rack with hanging tools
    parts.append(s3d.at(s3d.material(s3d.box("rack_post_l", 50, 50, 520), *GALV), x=-620, y=230, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("rack_post_r", 50, 50, 520), *GALV), x=620, y=230, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("rack_bar", 1290, 40, 40), *GALV), y=230, z=1360))
    for i, tx in enumerate((-420, -140, 140, 420)):
        parts.append(s3d.at(s3d.material(s3d.box(f"tool_{i}", 40, 20, 260), *DARK), x=tx, y=210, z=1100))
    return s3d.assembly("c12_rustbelt_repair_bench", *parts)
