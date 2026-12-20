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

    # Knock box with horizontal steel knock bar (110 x 110 x 96)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.box("knock_box", 110, 110, 96), *STEEL), x=-62, y=18, z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("knock_bar", 14, 110), *STEEL), x=-62, y=-37, z=86, rx=90))

        # Calibrated tamper: walnut handle + chrome base
        parts.append(s3d.at(s3d.material(s3d.cylinder("tamper_base", 54, 16), *CHROME), x=68, y=-36, z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tamper_handle", 34, 92), *WALNUT), x=68, y=-36, z=28))

    return s3d.assembly("food_espresso_tamper_knockbox", *parts)
