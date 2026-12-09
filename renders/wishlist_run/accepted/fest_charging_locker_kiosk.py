"""Solar-topped festival phone-charging locker tower with 12 glass bays."""
import sand3d as s3d

DARK_METAL = ("painted_metal", "#1E2226")
BLUE_METAL = ("painted_metal", "#1D4ED8")
GLASS = ("glass", "#E6F4F8")
GREEN_LED = ("light", "#4ADE80")

W, D, H = 680, 420, 1680


def build():
    parts = []
    # Base plinth (z=0..60)
    parts.append(s3d.at(s3d.material(s3d.box("locker_plinth", W, D, 60), *DARK_METAL), z=0))

    # 4 vertical corner posts (z=60..1520)
    for px in (-326, 326):
        for py in (-196, 196):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{px}_{py}", 28, 28, 1460), *DARK_METAL), x=px, y=py, z=60))

    # Back panel
    parts.append(s3d.at(s3d.material(s3d.box("locker_back", 624, 20, 1460), *DARK_METAL), y=190, z=60))

    # 3 horizontal shelf dividers (z=420, 740, 1060)
    for sz in (420, 740, 1060):
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_{sz}", 624, 360, 20), *DARK_METAL), y=10, z=sz))

    # 12 transparent glass locker doors (4 cols x 3 rows)
    for row in range(3):
        dz = 80 + row * 320
        for col in range(4):
            dx = -234 + col * 156
            parts.append(s3d.at(s3d.material(s3d.box(f"glass_door_{row}_{col}", 140, 12, 280), *GLASS), x=dx, y=-196, z=dz))

    # Top cap (z=1520..1560)
    parts.append(s3d.at(s3d.material(s3d.box("locker_top_cap", W, D, 40), *DARK_METAL), z=1520))

    # Angled blue solar panel (z=1560..1680)
    parts.append(s3d.at(s3d.material(s3d.box("solar_panel", 620, 360, 24), *BLUE_METAL), z=1560, rx=12))

    # 4 green status LEDs on front posts
    for row in range(3):
        parts.append(s3d.at(s3d.material(s3d.box(f"led_{row}", 16, 16, 16), *GREEN_LED), x=-326, y=-206, z=200 + row * 320))

    return s3d.assembly("fest_charging_locker_kiosk", *parts)
