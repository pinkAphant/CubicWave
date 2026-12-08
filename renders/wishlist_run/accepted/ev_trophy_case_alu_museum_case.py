"""Stylized low-poly aluminium museum trophy vitrine with glass box and light bar."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD4")
GLASS = ("glass", "#B8DCE8")
LIGHT = ("light", "#FFF2D0")
VELVET = ("velvet", "#1E2838")
GOLD = ("brass", "#E0B43E")

W, D, H = 1200, 550, 2050


def build():
    parts = []
    # Slim aluminium plinth base (z=0..180)
    plinth = s3d.at(s3d.material(s3d.box("vitrine_plinth", W, D, 180), *ALU), z=0)
    parts.append(plinth)

    # Four corner aluminium posts (z=180..1930)
    for px in (-W // 2 + 24, W // 2 - 24):
        for py in (-D // 2 + 24, D // 2 - 24):
            post = s3d.at(s3d.material(s3d.box(f"post_{px}_{py}", 48, 48, 1750), *ALU), x=px, y=py, z=180)
            parts.append(post)

    # Frameless glass box (front, back, left, right)
    glass_front = s3d.at(s3d.material(s3d.box("glass_front", W - 96, 12, 1750), *GLASS), y=-D // 2 + 24, z=180)
    glass_back = s3d.at(s3d.material(s3d.box("glass_back", W - 96, 12, 1750), *GLASS), y=D // 2 - 24, z=180)
    glass_left = s3d.at(s3d.material(s3d.box("glass_left", 12, D - 96, 1750), *GLASS), x=-W // 2 + 24, z=180)
    glass_right = s3d.at(s3d.material(s3d.box("glass_right", 12, D - 96, 1750), *GLASS), x=W // 2 - 24, z=180)
    parts.extend([glass_front, glass_back, glass_left, glass_right])

    # Interior velvet shelves + stylized trophies
    for sz in (620, 1120, 1620):
        shelf = s3d.at(s3d.material(s3d.box(f"velvet_shelf_{sz}", W - 120, D - 120, 24), *VELVET), z=sz)
        parts.append(shelf)
        for tx in (-320, 0, 320):
            with s3d.facets(8):
                cup = s3d.at(s3d.material(s3d.cylinder(f"trophy_{sz}_{tx}", 90, 140), *GOLD), x=tx, y=0, z=sz + 24)
                parts.append(cup)

    # Overhead aluminium canopy + glowing light bar (z=1930..2050)
    canopy = s3d.at(s3d.material(s3d.box("vitrine_canopy", W, D, 80), *ALU), z=1930)
    light_bar = s3d.at(s3d.material(s3d.box("canopy_light_bar", W - 200, 120, 40), *LIGHT), z=1930)
    parts.extend([canopy, light_bar])

    return s3d.assembly("ev_trophy_case_alu_museum_case", *parts)
