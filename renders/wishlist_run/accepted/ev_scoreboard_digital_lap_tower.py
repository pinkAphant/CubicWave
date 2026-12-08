"""Stylized low-poly motorsports pit-lane digital lap tower with 4-sided LED readouts."""
import sand3d as s3d

STEEL = ("steel", "#24282E")
DARK = ("painted_metal", "#181B20")
LED = ("light", "#FFAA20")
TRIM = ("painted_metal", "#3A4048")


def build():
    parts = []
    # Base plinth seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("tower_plinth", 680, 680, 120), *DARK), z=0)
    parts.append(plinth)

    # Central steel pylon column (z=120..2280)
    with s3d.facets(12):
        column = s3d.at(s3d.material(s3d.cylinder("pylon_column", 360, 2160), *STEEL), z=120)
        parts.append(column)

    # 4-sided LED position readout display heads (z=1680..2280)
    for name, dx, dy, w, d in [
        ("front", 0, -220, 420, 240),
        ("back", 0, 220, 420, 240),
        ("left", -220, 0, 240, 420),
        ("right", 220, 0, 240, 420),
    ]:
        housing = s3d.at(s3d.material(s3d.box(f"display_housing_{name}", w, d, 600), *DARK), x=dx, y=dy, z=1680)
        parts.append(housing)

        if name == "front":
            for i in range(5):
                led = s3d.at(s3d.material(s3d.box(f"led_pos_{name}_{i}", 280, 20, 64), *LED), x=0, y=-342, z=1740 + i * 104)
                parts.append(led)
        elif name == "back":
            for i in range(5):
                led = s3d.at(s3d.material(s3d.box(f"led_pos_{name}_{i}", 280, 20, 64), *LED), x=0, y=342, z=1740 + i * 104)
                parts.append(led)
        elif name == "left":
            for i in range(5):
                led = s3d.at(s3d.material(s3d.box(f"led_pos_{name}_{i}", 20, 280, 64), *LED), x=-342, y=0, z=1740 + i * 104)
                parts.append(led)
        else:
            for i in range(5):
                led = s3d.at(s3d.material(s3d.box(f"led_pos_{name}_{i}", 20, 280, 64), *LED), x=342, y=0, z=1740 + i * 104)
                parts.append(led)

    # Top cap & antenna mast (z=2280..2650)
    with s3d.facets(12):
        cap = s3d.at(s3d.material(s3d.cone("tower_cap", 420, 120, d2=80), *TRIM), z=2280)
        mast = s3d.at(s3d.material(s3d.cylinder("antenna_mast", 48, 250), *LED), z=2400)
        parts.extend([cap, mast])

    return s3d.assembly("ev_scoreboard_digital_lap_tower", *parts)
