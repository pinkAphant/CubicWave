"""10-bay radiation dosimeter charging dock seated at z=0."""
import sand3d as s3d

STEEL = ("painted_metal", "#4C5258")
POCKET = ("plastic", "#222428")
LED = ("light", "#44DD66")
SWITCH = ("plastic", "#C83228")


def build():
    parts = []
    # Sloped steel console (640 x 280 x 420)
    base = s3d.at(s3d.material(s3d.box("console_base", 640, 280, 120), *STEEL), z=0)
    upper = s3d.at(s3d.material(s3d.box("console_upper", 640, 280, 300), *STEEL), z=120)
    parts.extend([base, upper])

    # Ten recessed charging pockets (2 rows x 5 cols)
    with s3d.facets(8):
        for row in range(2):
            for col in range(5):
                px = -240 + col * 120
                py = -60 + row * 120
                pocket = s3d.at(s3d.material(s3d.box(f"pocket_{row}_{col}", 84, 84, 24), *POCKET), x=px, y=py, z=400)
                led = s3d.at(s3d.material(s3d.cylinder(f"led_{row}_{col}", 16, 12), *LED), x=px, y=py - 52, z=408)
                parts.extend([pocket, led])

    # Master power toggle
    toggle = s3d.at(s3d.material(s3d.box("master_toggle", 24, 16, 20), *SWITCH), x=260, y=-100, z=400)
    parts.append(toggle)

    return s3d.assembly("hazmat_dosimeter_charging_rack", *parts)
