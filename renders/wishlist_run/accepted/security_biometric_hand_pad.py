"""Retro-sci-fi handprint biometric scanner stand seated at z=0."""
import sand3d as s3d

STEEL = ("painted_metal", "#4A5866")
PLASTIC = ("plastic", "#24262A")
GLOW = ("light", "#44DDFF")


def build():
    parts = []
    # Base plate seated at z=0
    base = s3d.at(s3d.material(s3d.box("scanner_base", 320, 340, 36), *STEEL), z=0)
    parts.append(base)

    # Steel stanchion column
    with s3d.facets(10):
        stanchion = s3d.at(
            s3d.material(s3d.cylinder("scanner_stanchion", 110, 1020), *STEEL),
            z=36,
        )
        parts.append(stanchion)

    # 35-degree sloped palm-plate platen at top (z=1056..1280)
    platen = s3d.at(
        s3d.material(s3d.box("palm_platen", 280, 260, 224), *PLASTIC),
        z=1056,
        rx=35,
    )
    parts.append(platen)

    # Glowing scan grid and pin guides on platen face
    for i in range(3):
        bar = s3d.at(
            s3d.material(s3d.box(f"scan_grid_{i}", 220, 14, 12), *GLOW),
            x=0,
            y=-40 + i * 40,
            z=1160 + i * 28,
            rx=35,
        )
        parts.append(bar)

    return s3d.assembly("security_biometric_hand_pad", *parts)
