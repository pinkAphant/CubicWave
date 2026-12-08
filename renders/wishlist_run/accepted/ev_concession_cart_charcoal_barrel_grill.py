"""Horizontally split steel 55-gallon drum smoker on an angle-iron cart."""
import sand3d as s3d

STEEL = ("steel", "#22262C")
OAK = ("oak", "#8A5E36")
RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#C8D0D8")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{sx}_{sy}", 220, 48), *RUBBER), x=sx * 620, y=sy * 320, z=110, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_lower", 560, 420), *STEEL), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_upper", 560, 380), *STEEL), z=640))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chimney_stack", 120, 320), *STEEL), x=180, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("oak_shelf", 1450, 220, 36), *OAK), y=-380, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("grate_bar", 480, 24, 24), *CHROME), y=-300, z=656))
    return s3d.assembly("ev_concession_cart_charcoal_barrel_grill", *parts)
