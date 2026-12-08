"""Hydraulic-stance lowrider sedan with 100-spoke wire wheels and rear spare kit."""
import sand3d as s3d

PURPLE = ("painted_metal", "#5A2478")
CHROME = ("chrome", "#CFD6DC")
BRASS = ("brass", "#D4A83C")
RUBBER = ("rubber", "#1E2024")
GLASS = ("glass", "#243848")
LIGHT = ("light", "#F2E8C8")
RED = ("light", "#C82824")

WHEEL_D = 680
WHEEL_W = 220


def _wire_wheel(name, x_pos, y_pos):
    parts = []
    with s3d.facets(14):
        tire = s3d.at(s3d.material(s3d.cylinder(f"{name}_tire", WHEEL_D, WHEEL_W), *RUBBER), ry=90, x=x_pos - WHEEL_W // 2, y=y_pos, z=WHEEL_D // 2)
        rim = s3d.at(s3d.material(s3d.cylinder(f"{name}_rim", 420, WHEEL_W - 20), *BRASS), ry=90, x=x_pos - (WHEEL_W - 20) // 2, y=y_pos, z=WHEEL_D // 2)
        parts.extend([tire, rim])
    for i in range(10):
        parts.append(s3d.at(s3d.material(s3d.box(f"{name}_spoke_{i}", 16, 16, 220), *BRASS), x=x_pos + (10 if i % 2 == 0 else -10), y=y_pos, z=WHEEL_D // 2 + 100, ry=i * 36))
    return s3d.group(name, *parts)


def build():
    parts = []
    # Lowrider chassis lowered to z=120
    parts.append(s3d.at(s3d.material(s3d.box("lowrider_chassis", 1820, 5080, 180), *PURPLE), z=120))
    # Sweeping lowrider body sides
    parts.append(s3d.at(s3d.material(s3d.box("body_lower", 1920, 5120, 420), *PURPLE), z=300))
    parts.append(s3d.at(s3d.material(s3d.box("hood_scoop", 680, 1200, 120), *PURPLE), y=-1520, z=720))
    # Chrome trim spears along sides
    parts.append(s3d.at(s3d.material(s3d.box("spear_l", 24, 4200, 48), *CHROME), x=-964, z=520))
    parts.append(s3d.at(s3d.material(s3d.box("spear_r", 24, 4200, 48), *CHROME), x=964, z=520))
    # Greenhouse cabin
    parts.append(s3d.at(s3d.material(s3d.box("cabin_core", 1640, 2400, 520), *GLASS), y=180, z=720))
    parts.append(s3d.at(s3d.material(s3d.box("roof_panel", 1560, 2100, 80), *PURPLE), y=220, z=1240))
    # Bumpers
    parts.append(s3d.at(s3d.material(s3d.box("front_bumper", 1960, 160, 120), *CHROME), y=-2540, z=280))
    parts.append(s3d.at(s3d.material(s3d.box("rear_bumper", 1960, 160, 120), *CHROME), y=2540, z=280))
    # Continental spare kit on rear bumper
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rear_spare_tire", 640, 200), *RUBBER), rx=90, x=0, y=2620, z=340))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rear_spare_rim", 400, 220), *BRASS), rx=90, x=0, y=2630, z=340))
    # Headlights & taillights
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"headlight_{sx}", 220, 80, 140), *LIGHT), x=sx * 680, y=-2560, z=520))
        parts.append(s3d.at(s3d.material(s3d.box(f"taillight_{sx}", 260, 80, 140), *RED), x=sx * 660, y=2560, z=520))
    # 100-spoke wire wheels (4 corners)
    for i, (wx, wy) in enumerate(((-920, -1620), (920, -1620), (-920, 1620), (920, 1620))):
        parts.append(_wire_wheel(f"wire_wheel_{i}", wx, wy))
    return s3d.assembly("roadtrip_lowrider_impala", *parts)
