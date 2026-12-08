"""Pair of mini garden-stake scarecrows in oak planter box."""
import sand3d as s3d

OAK = ("oak", "#704E32")
PINE = ("pine", "#C9A452")
ORANGE = ("fabric", "#D46B2A")
PURPLE = ("fabric", "#5C3B78")


def build():
    parts = []
    # Oak planter box base (640 x 260 x 180 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("planter_box", 640, 260, 180), *OAK), z=0))

    with s3d.facets(8):
        for idx, (sx, hat_mat) in enumerate(((-160, ORANGE), (160, PURPLE))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stake_{idx}", 36, 740), *OAK), x=sx, z=180))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"body_{idx}", 110, 260), *PINE), x=sx, z=420))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"hat_brim_{idx}", 180, 18), *hat_mat), x=sx, z=680))
            parts.append(s3d.at(s3d.material(s3d.cone(f"hat_cone_{idx}", 120, 140, d2=24), *hat_mat), x=sx, z=698))

    return s3d.assembly("sd_scarecrow_twin_mini_garden", *parts)
