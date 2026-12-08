"""Octagonal iris-aperture submarine bulkhead module with 8-segment shutter."""
import sand3d as s3d

STEEL = ("steel", "#4C5258")
BRUSHED = ("brushed_steel", "#90969C")
BRASS = ("brass", "#C29B44")
DARK = ("painted_metal", "#22262C")

W, D, H = 1250, 320, 1850


def build():
    parts = []
    # Square outer frame (1250 x 320 x 1850)
    bot_plate = s3d.at(s3d.material(s3d.box("frame_bottom", W, D, 120), *STEEL), z=0)
    top_plate = s3d.at(s3d.material(s3d.box("frame_top", W, D, 120), *STEEL), z=1730)
    left_col = s3d.at(s3d.material(s3d.box("frame_left", 180, D, 1610), *STEEL), x=-535, z=120)
    right_col = s3d.at(s3d.material(s3d.box("frame_right", 180, D, 1610), *STEEL), x=535, z=120)
    parts.extend([bot_plate, top_plate, left_col, right_col])

    # Octagonal iris housing ring (d=1120, y=+20)
    with s3d.facets(8):
        iris_ring = s3d.at(
            s3d.material(s3d.tube("iris_housing_ring", 1120, 920, 140), *BRUSHED),
            y=20, z=925, rx=90,
        )
        parts.append(iris_ring)

    # 8 overlapping brushed_steel iris blades (stepped in Y to avoid coplanar z-fighting)
    for i in range(8):
        blade = s3d.at(
            s3d.material(s3d.box(f"iris_blade_{i}", 220, 24, 420), *BRUSHED),
            x=0, y=-20 - i * 4, z=715, ry=i * 45,
        )
        parts.append(blade)

    # Exterior brass keypad box on right column
    keypad = s3d.at(s3d.material(s3d.box("brass_keypad", 120, 60, 180), *BRASS), x=535, y=-190, z=925)
    parts.append(keypad)

    return s3d.assembly("codelock_hatch_iris_sub", *parts)
