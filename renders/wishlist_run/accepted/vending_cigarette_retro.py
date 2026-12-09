"""Mid-century painted_metal pull-knob cigarette vending machine seated at z=0."""
import sand3d as s3d

RED = ("painted_metal", "#C43228")
CHROME = ("chrome", "#C4CCD4")
GLASS = ("glass", "#D8EEF5")
DARK = ("steel", "#222428")


def build():
    parts = []
    # Main cabinet (660 x 440 x 1480 at y=+20) + mirror header (140 mm tall)
    cab = s3d.at(s3d.material(s3d.box("cabinet_body", 660, 440, 1480), *RED), y=20, z=0)
    header = s3d.at(s3d.material(s3d.box("chrome_header", 660, 440, 140), *CHROME), y=20, z=1480)
    parts.extend([cab, header])

    # Front glass display window + 3 rows of cigarette packs
    win = s3d.at(s3d.material(s3d.box("display_window", 420, 16, 560), *GLASS), x=-60, y=-206, z=760)
    parts.append(win)
    for r_idx in range(3):
        shelf = s3d.at(s3d.material(s3d.box(f"pack_row_{r_idx}", 400, 24, 40), *DARK), x=-60, y=-196, z=820 + r_idx * 160)
        parts.append(shelf)

    # 6 chrome pull-knob plungers on lower front
    with s3d.facets(6):
        for k_i in range(6):
            kx = -220 + (k_i % 3) * 140
            kz = 320 + (k_i // 3) * 140
            knob = s3d.at(s3d.material(s3d.cylinder(f"plunger_knob_{k_i}", 48, 44), *CHROME), x=kx, y=-200, z=kz, rx=90)
            parts.append(knob)

    # Chrome coin slot & delivery chute
    coin = s3d.at(s3d.material(s3d.box("coin_mech", 120, 36, 180), *CHROME), x=210, y=-208, z=620)
    chute = s3d.at(s3d.material(s3d.box("delivery_chute", 320, 36, 160), *DARK), x=-60, y=-208, z=220)
    parts.extend([coin, chute])

    return s3d.assembly("vending_cigarette_retro", *parts)
