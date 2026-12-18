"""Rooftop industrial rusted exhaust fan mushroom hood with elbow duct."""
import sand3d as s3d

RUST = ("steel", "#8A432B")
SLATE = ("steel", "#4F565E")
DARK = ("steel", "#26282C")


def build():
    parts = []
    # Base curb flange seated at z=0
    curb = s3d.at(s3d.material(s3d.box("curb_flange", 620, 620, 90), *SLATE), z=0)
    parts.append(curb)

    with s3d.facets(8):
        # Vertical duct riser
        riser = s3d.at(s3d.material(s3d.cylinder("duct_riser", 420, 680), *RUST), z=90)
        # Mushroom exhaust hood cone
        hood = s3d.at(s3d.material(s3d.cone("exhaust_hood", 1100, 340, d2=320), *RUST), z=770)
        # Top vent cap
        cap = s3d.at(s3d.material(s3d.cylinder("fan_cap", 380, 120), *SLATE), z=1110)
        # Side elbow duct pipe
        elbow = s3d.at(s3d.material(s3d.cylinder("side_elbow_pipe", 320, 680), *SLATE), x=210, z=420, ry=90)
        parts.extend([riser, hood, cap, elbow])

    return s3d.assembly("roof_rust_exhaust_hood_duct", *parts)
