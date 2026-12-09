"""Barista espresso prep station with rubber tamping mat, knock box, and calibrated tamper."""
import sand3d as s3d

RUBBER = ("rubber", "#1E2024")
STEEL = ("steel", "#23262C")
WALNUT = ("walnut", "#5E3A20")
CHROME = ("chrome", "#D4DCE2")


def build():
    parts = []
    # Corner rubber tamping mat (260 x 180 x 12)
    parts.append(s3d.at(s3d.material(s3d.box("tamping_mat", 260, 180, 12), *RUBBER), z=0))

    # Knock box with front bar (120 x 120 x 105)
    parts.append(s3d.at(s3d.material(s3d.box("knock_box", 120, 120, 105), *STEEL), x=-60, y=10, z=12))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("knock_bar", 14, 120), *CHROME), x=-120, y=-50, z=95, ry=90))

        # Calibrated tamper (base 72, height 95)
        parts.append(s3d.at(s3d.material(s3d.cylinder("tamper_base", 72, 22), *CHROME), x=72, y=-20, z=12))
        parts.append(s3d.at(s3d.material(s3d.cone("tamper_handle", 36, 73, d2=46), *WALNUT), x=72, y=-20, z=34))

    return s3d.assembly("food_espresso_tamper_knockbox", *parts)
