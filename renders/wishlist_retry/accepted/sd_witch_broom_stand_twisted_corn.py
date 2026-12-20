"""Upright witch's broom on display stand seated at z=0 (340x340x1380 mm)."""
import sand3d as s3d

OAK = ("oak", "#5A3B24")
PINE = ("pine", "#C9A85C")
RUBBER = ("rubber", "#222428")
WALNUT = ("walnut", "#4C3220")


def build():
    parts = []
    # Cross-foot base: two 340x40x40 oak bars overlapping at the centre
    parts.append(s3d.material(s3d.box("cross_foot_x", 340, 40, 40), *OAK))
    parts.append(s3d.at(s3d.material(s3d.box("cross_foot_y", 40, 340, 40), *OAK), z=0))

    # Flared bristle cone seated on the cross foot
    with s3d.facets(12):
        bristle = s3d.material(s3d.cone("pine_bristles", 220, 560, d2=90), *PINE)
        parts.append(s3d.at(bristle, z=40))

    # Two rubber binding straps around the bristle cone
    for i, z in enumerate((140, 340)):
        parts.append(s3d.at(s3d.material(s3d.box(f"strap_{i}", 200, 200, 24), *RUBBER), z=z))

    # Crooked walnut shaft: straight lower section plus offset crooked top
    with s3d.facets(8):
        shaft = s3d.material(s3d.cylinder("walnut_shaft", 36, 780), *WALNUT)
        parts.append(s3d.at(shaft, z=600))
        crook = s3d.material(s3d.cylinder("crooked_top", 36, 220), *WALNUT)
        parts.append(s3d.at(crook, x=60, z=1160, ry=-12))

    return s3d.assembly("sd_witch_broom_stand_twisted_corn", *parts)
