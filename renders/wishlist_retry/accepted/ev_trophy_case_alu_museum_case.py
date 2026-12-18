"""Stylized low-poly aluminium museum trophy vitrine with overhead light bar."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD4")
GLASS = ("glass", "#B8DCE8")
LIGHT = ("light", "#FFF2D0")
VELVET = ("velvet", "#1E2838")
GOLD = ("brass", "#E0B43E")
SILVER = ("chrome", "#D8E0E8")


def build():
    parts = []
    # Slim aluminium plinth base (z=0..120)
    parts.append(s3d.at(s3d.material(s3d.box("vitrine_plinth", 1200, 550, 120), *ALU), z=0))

    # Four corner aluminium posts (z=120..2050)
    for px in (-585, 585):
        for py in (-260, 260):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{px}_{py}", 30, 30, 1930), *ALU), x=px, y=py, z=120))

    # Frameless glass box (5 shelves)
    for sz in (120, 460, 800, 1140, 1480, 2020):
        parts.append(s3d.at(s3d.material(s3d.box(f"glass_shelf_{sz}", 1140, 490, 16), *GLASS), z=sz))
    parts.append(s3d.at(s3d.material(s3d.box("glass_back", 1140, 12, 1884), *GLASS), y=245, z=136))
    parts.append(s3d.at(s3d.material(s3d.box("glass_front", 1140, 12, 1884), *GLASS), y=-245, z=136))
    parts.append(s3d.at(s3d.material(s3d.box("glass_left", 12, 478, 1884), *GLASS), x=-564, z=136))
    parts.append(s3d.at(s3d.material(s3d.box("glass_right", 12, 478, 1884), *GLASS), x=564, z=136))

    # Velvet display shelves + stylized trophies
    with s3d.facets(8):
        for idx, sz in enumerate((476, 816, 1156, 1496)):
            parts.append(s3d.at(s3d.material(s3d.box(f"velvet_pad_{idx}", 1080, 420, 14), *VELVET), z=sz))
            for tx in (-320, 0, 320):
                mat = GOLD if (tx == 0) else SILVER
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"troph_cup_{idx}_{tx}", 90, 140), *mat), x=tx, z=sz + 14))

    # Overhead light bar
    parts.append(s3d.at(s3d.material(s3d.box("light_bar", 1080, 60, 20), *LIGHT), z=2000))

    return s3d.assembly("ev_trophy_case_alu_museum_case", *parts)
