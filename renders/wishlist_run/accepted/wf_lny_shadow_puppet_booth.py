"""Traditional shadow-puppet theater kiosk with backlit screen and ornate roof."""
import sand3d as s3d

RED = ("painted_metal", "#A61C1C")
SCREEN = ("light", "#FFDF99")
WOOD = ("walnut", "#5E3A20")
GOLD = ("brass", "#D4A446")

WIDTH = 1100
DEPTH = 540
HEIGHT = 1620


def build():
    parts = []
    # Folding wood frame legs (z=0..860)
    for sx in (-480, 480):
        for sy in (-200, 200):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 56, 56, 860), *RED), x=sx, y=sy, z=0))

    # Lower table deck (z=860..900)
    parts.append(s3d.at(s3d.material(s3d.box("table_deck", WIDTH, DEPTH, 40), *WOOD), z=860))

    # Backlit screen window frame (z=900..1420)
    parts.append(s3d.at(s3d.material(s3d.box("screen_back", WIDTH - 80, 24, 520), *RED), y=180, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("screen_glow", WIDTH - 160, 16, 440), *SCREEN), y=160, z=940))
    for sx in (-480, 480):
        parts.append(s3d.at(s3d.material(s3d.box(f"screen_post_{sx}", 56, 56, 520), *RED), x=sx, y=-200, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("screen_lintel", WIDTH, 60, 60), *GOLD), y=-200, z=1360))

    # Ornate roof eaves (z=1420..1620)
    parts.append(s3d.at(s3d.material(s3d.box("roof_eave", WIDTH + 60, DEPTH + 60, 40), *GOLD), z=1420))
    parts.append(s3d.at(s3d.material(s3d.wedge("roof_peak", WIDTH - 40, DEPTH - 40, 160), *RED), z=1460))

    return s3d.assembly("wf_lny_shadow_puppet_booth", *parts)
