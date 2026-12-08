"""Towable folding solar-battery trailer with tilted glass solar wing."""
import sand3d as s3d

STEEL = ("steel", "#484C52")
SAND = ("painted_metal", "#D4CFC4")
GLASS = ("glass", "#1E324A")
FRAME = ("aluminium", "#B8BCC2")
RUBBER = ("rubber", "#222428")


def build():
    parts = []
    # Single-axle trailer chassis seated at z=0
    for sx in (-620, 620):
        parts.append(s3d.at(s3d.material(s3d.box(f"trailer_axle_{sx}", 120, 220, 220), *STEEL), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("trailer_chassis", 1500, 2400, 120), *STEEL), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("tow_bar", 80, 420, 80), *STEEL), y=-1380, z=180))

    # Inverter / battery enclosure
    parts.append(s3d.at(s3d.material(s3d.box("inverter_enclosure", 1320, 1800, 920), *SAND), z=240))
    parts.append(s3d.at(s3d.material(s3d.box("vent_grille", 900, 40, 420), *STEEL), y=-910, z=420))

    # Wide tilted glass solar wing array (top at z=1650)
    parts.append(s3d.at(s3d.material(s3d.box("solar_frame", 1650, 2000, 60), *FRAME), z=1160, rx=-14))
    parts.append(s3d.at(s3d.material(s3d.box("solar_glass", 1570, 1920, 24), *GLASS), z=1210, rx=-14))

    return s3d.assembly("generator_mobile_solar_trailer", *parts)
