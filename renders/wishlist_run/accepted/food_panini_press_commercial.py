"""Ribbed cast-iron commercial panini sandwich press."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C8D0D8")
DARK = ("steel", "#23262C")
ORANGE = ("plastic", "#FF924C")


def build():
    parts = []
    # Lower housing (380 x 410 x 96)
    lower = s3d.at(s3d.material(s3d.box("press_lower_housing", 380, 410, 96), *STEEL), z=0)
    parts.append(lower)

    # Heavy upper platen (360 x 390 x 74)
    upper = s3d.at(s3d.material(s3d.box("press_upper_platen", 360, 390, 74), *DARK), z=96)
    parts.append(upper)

    # Counterbalanced handle on rear (+Y)
    with s3d.facets(8):
        for i, hx in enumerate((-140, 140)):
            arm = s3d.at(s3d.material(s3d.box(f"handle_arm_{i}", 24, 110, 24), *DARK), x=hx, y=150, z=130)
            parts.append(arm)
        grip = s3d.at(s3d.material(s3d.cylinder("handle_grip", 32, 320), *DARK), x=-160, y=200, z=142, ry=90)
        parts.append(grip)

    # Orange temp dial on front (-Y)
    with s3d.facets(8):
        dial = s3d.at(s3d.material(s3d.cylinder("temp_dial", 48, 24), *ORANGE), x=120, y=-190, z=48, rx=90)
        parts.append(dial)

    return s3d.assembly("food_panini_press_commercial", *parts)
