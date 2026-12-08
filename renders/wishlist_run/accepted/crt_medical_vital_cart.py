"""Rolling hospital CRT vital-signs monitor cart with lower telemetry box."""
import sand3d as s3d

STEEL = ("brushed_steel", "#969CA2")
BODY = ("painted_metal", "#C6C2B6")
PLASTIC = ("plastic", "#D8D4CA")
SCREEN = ("light", "#44DD66")
DARK = ("plastic", "#22252A")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Four caster wheels at z=0..60 (ry=90 centers Z at z_arg)
    with s3d.facets(8):
        for i, (cx, cy) in enumerate(((-240, -230), (240, -230), (-240, 230), (240, 230))):
            wheel = s3d.at(s3d.material(s3d.cylinder(f"caster_wheel_{i}", 60, 36), *RUBBER), x=cx - 18, y=cy, z=30, ry=90)
            parts.append(wheel)

    # Brushed steel trolley chassis frame (580 x 560)
    chassis = s3d.at(s3d.material(s3d.box("trolley_chassis", 580, 560, 36), *STEEL), x=0, y=0, z=54)
    parts.append(chassis)

    # Four corner tubular posts (z=90..1280)
    for i, (px, py) in enumerate(((-260, -250), (260, -250), (-260, 250), (260, 250))):
        post = s3d.at(s3d.material(s3d.box(f"trolley_post_{i}", 32, 32, 1190), *STEEL), x=px, y=py, z=90)
        parts.append(post)

    # Lower telemetry box (z=120..480)
    lower_box = s3d.at(s3d.material(s3d.box("telemetry_box", 500, 480, 360), *BODY), x=0, y=0, z=120)
    parts.append(lower_box)

    # Upper shelf (z=520..560)
    shelf = s3d.at(s3d.material(s3d.box("upper_shelf", 560, 520, 40), *STEEL), x=0, y=0, z=520)
    parts.append(shelf)

    # Upper CRT display housing (z=560..1040) + glowing green waveform screen + dark bezel
    crt_housing = s3d.at(s3d.material(s3d.box("crt_housing", 480, 420, 480), *PLASTIC), x=0, y=20, z=560)
    crt_bezel = s3d.at(s3d.material(s3d.box("crt_bezel", 420, 24, 380), *DARK), x=0, y=-196, z=610)
    crt_screen = s3d.at(s3d.material(s3d.box("crt_waveform_screen", 360, 16, 300), *SCREEN), x=0, y=-204, z=650)
    parts.extend([crt_housing, crt_bezel, crt_screen])

    # Top handlebar (z=1240..1280)
    handle = s3d.at(s3d.material(s3d.box("top_handlebar", 580, 36, 40), *STEEL), x=0, y=-250, z=1240)
    parts.append(handle)

    return s3d.assembly("crt_medical_vital_cart", *parts)
