"""Rolling hospital CRT vital-signs monitor cart with lower telemetry box and upper CRT display."""
import sand3d as s3d

STEEL = ("brushed_steel", "#969CA2")
BODY = ("painted_metal", "#C6C2B6")
PLASTIC = ("plastic", "#D8D4CA")
SCREEN = ("light", "#44DD66")
RUBBER = ("rubber", "#24262A")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-220, 220):
            for sy in (-210, 210):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 64, 48), *RUBBER), x=sx, y=sy, z=0))

    # Four-caster brushed_steel trolley frame (580 x 560 x 1280)
    parts.append(s3d.at(s3d.material(s3d.box("trolley_base", 580, 560, 36), *STEEL), z=48))
    parts.append(s3d.at(s3d.material(s3d.box("trolley_mid", 580, 560, 36), *STEEL), z=440))
    parts.append(s3d.at(s3d.material(s3d.box("trolley_top", 580, 560, 36), *STEEL), z=1244))
    for sx in (-270, 270):
        for sy in (-260, 260):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 40, 40, 1160), *STEEL), x=sx, y=sy, z=84))

    # Lower telemetry box + upper CRT display with glowing green waveform screen
    parts.append(s3d.at(s3d.material(s3d.box("telemetry_box", 460, 420, 320), *BODY), z=476))
    parts.append(s3d.at(s3d.material(s3d.box("crt_display", 480, 420, 420), *PLASTIC), z=824))
    parts.append(s3d.at(s3d.material(s3d.box("crt_screen", 380, 24, 280), *SCREEN), y=-214, z=894))

    return s3d.assembly("crt_medical_vital_cart", *parts)
