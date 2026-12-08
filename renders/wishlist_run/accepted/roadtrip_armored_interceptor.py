"""Wasteland armored pursuit interceptor with ramming plow and roof tanks."""
import sand3d as s3d

PAINT = ("painted_metal", "#26282A")
STEEL = ("steel", "#4C5258")
RUBBER = ("rubber", "#1E2024")
GLASS = ("glass", "#243642")
LIGHT = ("light", "#F2E8C8")

W, L, H = 1980, 4820, 1400


def build():
    parts = []
    # 4 knobby tires (d=720, w=280) at z=0..720
    with s3d.facets(14):
        for sx in (-1, 1):
            for sy in (-1, 1):
                tire = s3d.at(
                    s3d.material(s3d.cylinder(f"tire_{sx}_{sy}", 720, 280), *RUBBER),
                    x=sx * 830,
                    y=sy * 1480,
                    z=360,
                    ry=90,
                )
                parts.append(tire)

    # Main lower chassis (z=220..680)
    parts.append(s3d.at(s3d.material(s3d.box("lower_chassis", 1720, 4520, 460), *PAINT), z=220))

    # Front ramming plow (z=120..620)
    parts.append(s3d.at(s3d.material(s3d.wedge("ramming_plow", 1880, 320, 500), *STEEL), y=-2250, z=120))

    # Cabin greenhouse (z=680..1320)
    parts.append(s3d.at(s3d.material(s3d.box("cabin_core", 1520, 2100, 640), *GLASS), y=120, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("cabin_roof", 1560, 2140, 80), *PAINT), y=120, z=1320))

    # Welded steel window louvers on side pillars
    for sx in (-1, 1):
        for ly in (-480, 120, 720):
            parts.append(s3d.at(s3d.material(s3d.box(f"louver_{sx}_{ly}", 40, 420, 480), *STEEL), x=sx * 770, y=ly, z=740))

    # Roof-mounted twin fuel tanks (z=1400)
    with s3d.facets(14):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"roof_tank_{sx}", 220, 1180), *STEEL), x=sx * 420, y=120, z=1290, rx=90))

    # Front headlights
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"headlight_{sx}", 220, 60, 140), *LIGHT), x=sx * 580, y=-2260, z=480))

    return s3d.assembly("roadtrip_armored_interceptor", *parts)
