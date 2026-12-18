"""Wheeled off-grid battery bank topped by twin tilted solar wings."""
import sand3d as s3d

STEEL = ("steel", "#383E45")
DARK = ("painted_metal", "#23282D")
CELL = ("glass", "#1C2E4A")
LED = ("light", "#38E89E")
RUBBER = ("rubber", "#1B1E22")

W, D, H = 1650, 1150, 1850


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{sx}_{sy}", 220, 80), *RUBBER),
                                    x=sx * 700, y=440 if sy > 0 else -440, z=110, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("chassis", W, D, 120), *STEEL), z=110))
    parts.append(s3d.at(s3d.material(s3d.box("battery_bank", 1450, 950, 620), *DARK), z=230))
    parts.append(s3d.at(s3d.material(s3d.box("inverter_display", 420, 80, 260), *LED), y=-490, z=480))

    # Twin tilted solar wings rising to z=1850
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"solar_wing_{sx}", 760, 1050, 40), *CELL),
                            x=sx * 420, z=1560, ry=-22 if sx < 0 else 22))
        parts.append(s3d.at(s3d.material(s3d.box(f"wing_post_{sx}", 60, 60, 720), *STEEL),
                            x=sx * 420, z=850))
    return s3d.assembly("ev_event_generator_solar_battery_cart", *parts)
