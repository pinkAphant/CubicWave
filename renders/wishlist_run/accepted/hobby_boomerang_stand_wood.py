"""Laminated boomerang resting upright on a grooved oak display stand (320x120x210 mm)."""
import sand3d as s3d

OAK = ("oak", "#B5733A")
WALNUT = ("walnut", "#4E301B")
RED = ("painted_metal", "#C82824")
CREAM = ("painted_metal", "#F2EAD8")


def build():
    parts = []
    # Walnut slotted display base seated at z=0
    base = s3d.at(s3d.material(s3d.box("walnut_stand_base", 180, 120, 24), *WALNUT), z=0)
    parts.append(base)

    # Upright V-shaped laminated boomerang wing (320 mm wide, 210 mm tall)
    wing_l = s3d.at(s3d.material(s3d.box("boomerang_wing_l", 180, 18, 34), *OAK), x=-80, z=120, ry=-24)
    wing_r = s3d.at(s3d.material(s3d.box("boomerang_wing_r", 180, 18, 34), *OAK), x=80, z=120, ry=24)
    parts.extend([wing_l, wing_r])

    # Painted stripes on the boomerang wings
    stripe_l = s3d.at(s3d.material(s3d.box("boomerang_stripe_l", 44, 22, 36), *RED), x=-110, z=138, ry=-24)
    stripe_r = s3d.at(s3d.material(s3d.box("boomerang_stripe_r", 44, 22, 36), *CREAM), x=110, z=138, ry=24)
    parts.extend([stripe_l, stripe_r])

    return s3d.assembly("hobby_boomerang_stand_wood", *parts)
