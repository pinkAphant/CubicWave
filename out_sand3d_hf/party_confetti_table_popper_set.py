import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 240, 180, 110
TRAY = ("fabric", "#faf7f2")
GREEN = ("plastic", "#15803d")
GOLD = ("brass", "#d4a843")


def build():
    parts = [
        s3d.at(s3d.material(s3d.box("display_tray_floor", 240, 180, 10), *TRAY), z=0),
        s3d.at(s3d.material(s3d.box("display_tray_back", 240, 10, 38), *TRAY), y=85, z=10),
    ]
    for side in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box("display_tray_side", 10, 160, 38), *TRAY), x=side * 115, z=10))
    with s3d.facets(8):
        for row in range(2):
            for col in range(3):
                i = row * 3 + col
                x, y = -72 + col * 72, -43 + row * 86
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"green_party_popper_{i}", 38, 66), *GREEN), x=x, y=y, z=10))
                parts.append(s3d.at(s3d.material(s3d.box(f"brass_foil_neck_{i}", 24, 24, 22), *GOLD), x=x, y=y, z=76))
                parts.append(s3d.at(s3d.material(s3d.box(f"pull_string_{i}", 10, 10, 12), *GOLD), x=x, y=y, z=98))
    return s3d.assembly("party_confetti_table_popper_set", *parts)
