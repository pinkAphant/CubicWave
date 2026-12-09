"""Upright witch's broom on display stand seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#5A3B24")
PINE = ("pine", "#C9A85C")
RUBBER = ("rubber", "#222428")
WALNUT = ("walnut", "#4C3220")


def build():
    parts = []
    # 340x340x40 oak cross-foot base
    cross_a = s3d.at(s3d.material(s3d.box("cross_foot_a", 340, 90, 40), *OAK), z=0)
    cross_b = s3d.at(s3d.material(s3d.box("cross_foot_b", 90, 340, 40), *OAK), z=0)
    parts.extend([cross_a, cross_b])

    # Flared pine bristle cone seated on base
    with s3d.facets(12):
        bristle = s3d.at(s3d.material(s3d.cone("pine_bristles", 220, 420, d2=90), *PINE), z=40)
        strap_lo = s3d.at(s3d.material(s3d.cylinder("broom_strap_lo", 190, 24), *RUBBER), z=140)
        strap_hi = s3d.at(s3d.material(s3d.cylinder("broom_strap_hi", 150, 24), *RUBBER), z=320)
        parts.extend([bristle, strap_lo, strap_hi])

    # Crooked walnut shaft rising to z=1380
    with s3d.facets(8):
        shaft = s3d.at(s3d.material(s3d.cylinder("walnut_shaft", 44, 920), *WALNUT), z=460)
        grip = s3d.at(s3d.material(s3d.cylinder("shaft_grip", 56, 120), *WALNUT), z=1260)
        parts.extend([shaft, grip])

    return s3d.assembly("sd_witch_broom_stand_twisted_corn", *parts)
