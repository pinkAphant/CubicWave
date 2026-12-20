"""Traditional shadow-puppet theater kiosk with backlit screen and ornate roof."""
import sand3d as s3d

RED = ("painted_metal", "#A61C1C")
SCREEN = ("light", "#FFDF99")
WOOD = ("oak", "#7A4E2D")
GOLD = ("brass", "#D6AA3C")

WIDTH = 1100
DEPTH = 540
HEIGHT = 1620


def build():
    parts = []
    # Base plinth at z=0 (1080 x 520 x 120)
    plinth = s3d.at(s3d.material(s3d.box("kiosk_plinth", 1080, 520, 120), *WOOD), z=0)
    parts.append(plinth)

    # Four corner posts (z=120..1420)
    for name, px, py in [
        ("post_fl", -505, -225),
        ("post_fr", 505, -225),
        ("post_bl", -505, 225),
        ("post_br", 505, 225),
    ]:
        post = s3d.at(s3d.material(s3d.box(name, 90, 90, 1300), *RED), x=px, y=py, z=120)
        parts.append(post)

    # Backlit screen window (inset 20 mm from front posts)
    screen = s3d.at(s3d.material(s3d.box("backlit_screen", 920, 24, 920), *SCREEN), y=200, z=260)
    parts.append(screen)

    # Front counter shelf
    counter = s3d.at(s3d.material(s3d.box("front_counter", 1000, 180, 48), *WOOD), y=-230, z=920)
    parts.append(counter)

    # Front valance beam
    valance = s3d.at(s3d.material(s3d.box("front_valance", 1010, 60, 120), *RED), y=-225, z=1240)
    parts.append(valance)

    # Ornate roof eaves (z=1420..1620)
    roof_1 = s3d.at(s3d.material(s3d.box("roof_eave_1", 1100, 540, 80), *RED), z=1420)
    roof_2 = s3d.at(s3d.material(s3d.box("roof_eave_2", 860, 380, 80), *GOLD), z=1500)
    roof_3 = s3d.at(s3d.material(s3d.box("roof_eave_3", 520, 220, 40), *RED), z=1580)
    parts.extend([roof_1, roof_2, roof_3])

    return s3d.assembly("wf_lny_shadow_puppet_booth", *parts)
