"""Festival hanabi mortar-tube launch rack with 12 angled steel tubes."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
STEEL = ("steel", "#42464B")
RED = ("painted_metal", "#C9322B")
GOLD = ("painted_metal", "#E0B43E")

W, D, H = 1450, 680, 1150


def build():
    parts = []
    # Braced pine timber rack frame seated at z=0
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"rack_post_{sx}_{sy}", 64, 64, 620), *PINE), x=sx * (W // 2 - 32), y=sy * (D // 2 - 32), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_deck", W, D, 48), *PINE), z=600))
    parts.append(s3d.at(s3d.material(s3d.box("rack_back_brace", W - 128, 36, 80), *PINE), y=D // 2 - 50, z=320))

    # 12 angled steel firework launch tubes (4 x 3) in 2 banks
    with s3d.facets(8):
        for bank, bx in enumerate((-360, 360)):
            for col in range(2):
                for row in range(3):
                    tx = bx + (col - 0.5) * 220
                    ty = (row - 1) * 190
                    mat = RED if (bank + col + row) % 2 == 0 else GOLD
                    parts.append(s3d.at(s3d.material(s3d.cylinder(f"tube_{bank}_{col}_{row}", 110, 520), *STEEL), x=tx, y=ty, z=648))
                    parts.append(s3d.at(s3d.material(s3d.cylinder(f"tube_collar_{bank}_{col}_{row}", 124, 48), *mat), x=tx, y=ty, z=1102))

    return s3d.assembly("wf_jp_firework_tube_rack", *parts)
