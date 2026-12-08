"""Folding 4-panel painted_metal DJ booth facade with backlit frosted acrylic front panels and dual deck shelf."""
import sand3d as s3d

METAL = ("painted_metal", "#1A1D22")
LED = ("light", "#40D8FF")
STEEL = ("brushed_steel", "#B8C0C8")
RUBBER = ("rubber", "#1E2024")

WIDTH = 1850
DEPTH = 780
HEIGHT = 1180


def build():
    parts = []
    # 4 folding painted_metal panels (z=0..1020)
    for side, px in [("left", -685), ("right", 685)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"booth_side_panel_{side}", 480, DEPTH, 1020), *METAL), x=px, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("booth_front_panel", 890, 48, 1020), *METAL), x=0, y=-366, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("booth_back_panel", 890, 48, 1020), *METAL), x=0, y=366, z=0))

    # Backlit frosted acrylic front panels (z=1020..1180)
    parts.append(s3d.at(s3d.material(s3d.box("led_front_acrylic", 1850, 24, 160), *LED), x=0, y=-378, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("led_back_acrylic", 1850, 24, 160), *LED), x=0, y=378, z=1020))

    # Dual deck shelf + brushed_steel CDJ decks + rubber jog wheels
    parts.append(s3d.at(s3d.material(s3d.box("dual_deck_shelf", 1850, 620, 40), *METAL), x=0, z=980))
    with s3d.facets(8):
        for side, dx in [("left", -420), ("right", 420)]:
            parts.append(s3d.at(s3d.material(s3d.box(f"cdj_deck_{side}", 320, 320, 48), *STEEL), x=dx, z=1020))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"jog_wheel_{side}", 160, 24), *RUBBER), x=dx, z=1068))

    return s3d.assembly("ev_dj_booth_led_front_facade", *parts)
