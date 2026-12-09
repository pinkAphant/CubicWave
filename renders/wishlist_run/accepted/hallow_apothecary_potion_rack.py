"""Two-tier spooky apothecary potion and skull bottle rack."""
import sand3d as s3d

OAK = ("oak", "#3F2718")
GLASS_PURPLE = ("glass", "#7C3AED")
GLASS_GREEN = ("glass", "#10B981")
GLASS_RED = ("glass", "#EF4444")
CORK = ("bark", "#8C5A34")
BONE = ("ceramic", "#E8E2D0")
PARCHMENT = ("fabric", "#E5E0D5")

WIDTH = 360
DEPTH = 140
HEIGHT = 320


def build():
    parts = []
    # Stepped oak shelf (360 x 140 x 24 at z=0)
    base_shelf = s3d.at(s3d.material(s3d.box("rack_base_shelf", WIDTH, DEPTH, 24), *OAK), z=0)
    parts.append(base_shelf)

    # Rear vertical oak backboard (z=24..320)
    backboard = s3d.at(s3d.material(s3d.box("rack_backboard", WIDTH, 16, 296), *OAK), y=62, z=24)
    parts.append(backboard)

    # Upper tier shelf (z=150..170)
    upper_shelf = s3d.at(s3d.material(s3d.box("rack_upper_shelf", WIDTH - 24, 90, 20), *OAK), y=10, z=150)
    parts.append(upper_shelf)

    # 6 varied corked flasks (3 on base shelf, 3 on upper shelf)
    flask_specs = [
        ("flask_purple_1", -120, -20, 24, 110, GLASS_PURPLE),
        ("flask_green_2", -40, -20, 24, 96, GLASS_GREEN),
        ("flask_red_3", 40, -20, 24, 120, GLASS_RED),
        ("flask_green_4", -120, 0, 170, 104, GLASS_GREEN),
        ("flask_red_5", -40, 0, 170, 116, GLASS_RED),
        ("flask_purple_6", 40, 0, 170, 92, GLASS_PURPLE),
    ]
    with s3d.facets(8):
        for name, fx, fy, fz, fh, mat in flask_specs:
            body = s3d.at(s3d.material(s3d.cylinder(name, 44, fh), *mat), x=fx, y=fy, z=fz)
            cork = s3d.at(s3d.material(s3d.cylinder(f"{name}_cork", 20, 24), *CORK), x=fx, y=fy, z=fz + fh)
            parts.extend([body, cork])

        # Skull decanter on right (x=120)
        skull_body = s3d.at(s3d.material(s3d.sphere("skull_decanter", 76), *BONE), x=120, y=-10, z=24)
        skull_cork = s3d.at(s3d.material(s3d.cylinder("skull_decanter_cork", 24, 28), *CORK), x=120, y=-10, z=92)
        parts.extend([skull_body, skull_cork])

    # Parchment tags on front edge of upper shelf
    for idx, tx in enumerate([-120, -40, 40], start=1):
        tag = s3d.at(s3d.material(s3d.box(f"parchment_tag_{idx}", 28, 10, 36), *PARCHMENT), x=tx, y=-38, z=134)
        parts.append(tag)

    return s3d.assembly("hallow_apothecary_potion_rack", *parts)
