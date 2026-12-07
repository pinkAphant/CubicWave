"""Novelty oversized fiberglass hotdog-shaped boardwalk kiosk cart (2100x1040x2260mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#E09F5A")
ACC = ("painted_metal", "#A83226")
TRIM = ("painted_metal", "#F4C400")
STEEL = ("steel", "#262A30")
RUBBER = ("rubber", "#181B20")
CHROME = ("chrome", "#D8E0E6")
GLASS = ("glass", "#DFF2F8")


def build():
    parts = []
    # Pneumatic wheels, undercarriage axle, and main insulated food cart body
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_tire_1", 420, 64), *RUBBER), x=-700, y=-450, z=210, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub_2", 180, 74), *CHROME), x=-700, y=-450, z=210, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_tire_3", 420, 64), *RUBBER), x=-700, y=450, z=210, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub_4", 180, 74), *CHROME), x=-700, y=450, z=210, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_tire_5", 420, 64), *RUBBER), x=700, y=-450, z=210, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub_6", 180, 74), *CHROME), x=700, y=-450, z=210, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_tire_7", 420, 64), *RUBBER), x=700, y=450, z=210, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub_8", 180, 74), *CHROME), x=700, y=450, z=210, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("chassis_9", 1840, 840, 80), *STEEL), z=210))
    # Oversized novelty hotdog bun and sausage counter shell
    parts.append(s3d.at(s3d.material(s3d.cylinder("bun_lower_10", 680, 1860), *BODY), z=640, ry=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("sausage_11", 420, 1980), *ACC), z=860, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("mustard_line_12", 1720, 70, 56), *TRIM), z=1070))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l_13", 220, 36, 36), *CHROME), x=-1020, y=-280, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r_14", 220, 36, 36), *CHROME), x=-1020, y=280, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("handle_grip_15", 38, 620, 38), *RUBBER), x=-1120, z=920))
    # Center pole and striped street-vendor umbrella
    parts.append(s3d.at(s3d.material(s3d.cylinder("umb_pole_16", 48, 1260), *CHROME), z=970))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("umbrella_top_17", 1840, 340, d2=140), *ACC), z=2040))
        parts.append(s3d.at(s3d.material(s3d.cylinder("umb_skirt_18", 1840, 80), *TRIM), z=1980))
    return s3d.assembly("hotdog_cart_giant_bun", *parts)
