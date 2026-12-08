"""Wheeled off-grid battery bank topped by twin tilted solar wings and inverter display."""
import sand3d as s3d

STEEL = ("steel", "#383E45")
DARK = ("painted_metal", "#23272C")
SOLAR = ("glass", "#1C2E4A")
FRAME = ("aluminium", "#B8C0C8")
LED = ("light", "#34EB72")
RUBBER = ("rubber", "#1B1E22")

W, D, H = 1650, 1150, 1850


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{sx}_{sy}", 180, 64), *RUBBER), x=sx * 720, y=sy * 460, z=90, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box("chassis", 1650, 1150, 120), *STEEL), z=140))
        parts.append(s3d.at(s3d.material(s3d.box("battery_bank", 1520, 1020, 760), *DARK), z=260))
        parts.append(s3d.at(s3d.material(s3d.box("inverter_display", 420, 80, 260), *STEEL), y=-540, z=620))
        parts.append(s3d.at(s3d.material(s3d.box("status_led", 120, 20, 60), *LED), y=-585, z=720))
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"mast_{sx}", 60, 60, 420), *FRAME), x=sx * 620, z=1020))
            parts.append(s3d.at(s3d.material(s3d.box(f"solar_wing_{sx}", 760, 1150, 40), *SOLAR), x=sx * 410, z=1520, rx=22))
    return s3d.assembly("ev_event_generator_solar_battery_cart", *parts)
