"""Aluminium festival stage truss portal with banners and PAR cans."""
import sand3d as s3d

ALU = ("aluminium", "#C8D0D8")
VELVET = ("velvet", "#1D4ED8")
CYAN = ("light", "#38BDF8")
PINK = ("light", "#EC4899")

W, D, H = 3600, 820, 2850


def build():
    parts = []
    # Twin box-truss towers (300 x 300 x 2550)
    for side, tx in [("left", -1650), ("right", 1650)]:
        for dy in (-130, 130):
            parts.append(s3d.at(s3d.material(s3d.box(f"truss_chord_{side}_{dy}", 300, 40, 2550), *ALU), x=tx, y=dy, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"truss_scrim_{side}", 260, 220, 2400), *VELVET), x=tx, y=0, z=0))

    # Horizontal truss beam bridging towers at z=2550..2850
    for dy in (-130, 130):
        parts.append(s3d.at(s3d.material(s3d.box(f"top_chord_{dy}", W, 40, 40), *ALU), x=0, y=dy, z=2810))
        parts.append(s3d.at(s3d.material(s3d.box(f"bot_chord_{dy}", W, 40, 40), *ALU), x=0, y=dy, z=2550))

    # 6 hanging stage PAR cans (3 alternating cyan/pink)
    with s3d.facets(8):
        for i in range(6):
            cx = -1250 + i * 500
            mat = CYAN if i % 2 == 0 else PINK
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"par_can_{i}", 180, 160), *mat), x=cx, y=0, z=2390))

    return s3d.assembly("fest_mainstage_truss_arch", *parts)
