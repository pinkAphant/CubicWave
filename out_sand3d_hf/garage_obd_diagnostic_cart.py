"""Rolling automotive ECU diagnostic computer trolley with sliding keyboard drawer."""
import sand3d as s3d

BLUE = ("painted_metal", "#22447A")
BLACK = ("painted_metal", "#262A30")
RUBBER = ("rubber", "#1E2024")
SCREEN = ("light", "#3EE876")
CHROME = ("chrome", "#D0D6DC")

WIDTH = 660
DEPTH = 540
HEIGHT = 1280
WHEEL_D = 80
SHELF_Z = 80


def build():
    parts = []
    # 4 caster wheels at z=0..80 (ry=90 centers Z at z_arg)
    with s3d.facets(8):
        for wx in (-304, 270):
            for wy in (-210, 210):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"cart_caster_{wx}_{wy}", WHEEL_D, 34), *RUBBER),
                    x=wx,
                    y=wy,
                    z=40,
                    ry=90,
                )
                parts.append(wheel)

    # Lower battery shelf (z=80..110)
    lower_shelf = s3d.at(
        s3d.material(s3d.box("cart_lower_shelf", WIDTH, DEPTH, 30), *BLACK),
        z=SHELF_Z,
    )
    parts.append(lower_shelf)

    # 4 vertical corner posts (z=110..860)
    for px in (-312, 312):
        for py in (-252, 252):
            post = s3d.at(
                s3d.material(s3d.box(f"cart_post_{px}_{py}", 32, 32, 750), *BLACK),
                x=px,
                y=py,
                z=110,
            )
            parts.append(post)

    # Mid hollowed drawer housing (z=680..860, inset from corner posts)
    housing_outer = s3d.at(
        s3d.material(s3d.box("diag_drawer_housing", 580, 476, 180), *BLUE),
        z=680,
    )
    housing_cavity = s3d.at(
        s3d.box("diag_drawer_cavity", 520, 460, 130),
        y=-16,
        z=705,
    )
    drawer_housing = s3d.cut(housing_outer, housing_cavity)
    parts.append(drawer_housing)

    # Sliding keyboard/cable drawer on prismatic joint diag_drawer_slide
    drawer_box = s3d.at(
        s3d.material(s3d.box("diag_drawer_tray", 510, 430, 110), *BLACK),
        y=-15,
        z=710,
    )
    drawer_face = s3d.at(
        s3d.material(s3d.box("diag_drawer_face", 540, 24, 140), *BLUE),
        y=-240,
        z=700,
    )
    drawer_handle = s3d.at(
        s3d.material(s3d.box("diag_drawer_handle", 180, 18, 22), *CHROME),
        y=-261,
        z=760,
    )
    drawer_group = s3d.group("diag_drawer_group", drawer_box, drawer_face, drawer_handle)
    drawer_joint = s3d.joint(
        "diag_drawer_slide",
        drawer_group,
        on=s3d.bbox(drawer_housing, "-Y"),
        kind="prismatic",
        axis="-Y",
        range=(0, 300),
    )
    parts.append(drawer_joint)

    # Top work deck (z=860..900)
    top_deck = s3d.at(
        s3d.material(s3d.box("cart_top_deck", WIDTH, DEPTH, 40), *BLUE),
        z=860,
    )
    parts.append(top_deck)

    # Angled top monitor hood (z=900..1280)
    monitor_hood = s3d.at(
        s3d.material(s3d.box("diag_monitor_hood", 560, 240, 380), *BLACK),
        y=80,
        z=900,
    )
    screen = s3d.at(
        s3d.material(s3d.box("diag_oscilloscope_screen", 460, 20, 280), *SCREEN),
        y=-36,
        z=950,
    )
    parts.extend([monitor_hood, screen])

    # Coiled black OBD diagnostic cable on side
    with s3d.facets(8):
        cable_coil = s3d.at(
            s3d.material(s3d.torus("obd_cable_coil", 160, 20), *RUBBER),
            x=-310,
            y=40,
            z=680,
            ry=90,
        )
        parts.append(cable_coil)

    return s3d.assembly("garage_obd_diagnostic_cart", *parts)
