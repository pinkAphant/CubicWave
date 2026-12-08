"""Seated burlap pumpkin-head porch scarecrow with blue overalls and straw."""
import sand3d as s3d

BURLAP = ("fabric", "#b5895a")
BLUE = ("velvet", "#1d4ed8")
STRAW = ("oak", "#d9a05b")
PLAID = ("fabric", "#991b1b")
FELT = ("fabric", "#292524")
EYE = ("glossy_plastic", "#111827")


def build():
    parts = []
    with s3d.facets(8):
        for side, x in (("left", -65), ("right", 65)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"boot_{side}", 76, 110), *EYE), x=x, y=-105, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"straw_leg_{side}", 62, 220), *STRAW), x=x, y=-20, z=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("overalls_body", 250), *BLUE), y=10, z=250))
        parts.append(s3d.at(s3d.material(s3d.box("plaid_shirt", 220, 100, 150), *PLAID), y=-70, z=390))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck", 70, 70), *BURLAP), z=500))
        parts.append(s3d.at(s3d.material(s3d.sphere("pumpkin_head", 220), *BURLAP), y=0, z=550))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hat_brim", 340, 20), *FELT), z=750))
        parts.append(s3d.at(s3d.material(s3d.cone("floppy_hat_crown", 220, 150, d2=70), *FELT), z=770))
        for side, x in (("left", -145), ("right", 145)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"straw_arm_{side}", 54, 190), *STRAW), x=x, y=0, z=430, ry=90))
        for side, x in (("left", -42), ("right", 42)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"button_eye_{side}", 28), *EYE), x=x, y=-98, z=650))
    return s3d.assembly("hallow_scarecrow_porch_seated", *parts)
