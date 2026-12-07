"""Classic counterbalanced dark emerald architect desk lamp with arm_hinge and shade_hinge."""
import sand3d as s3d

EMERALD = ("painted_metal", "#2E5A4C")
SWITCH_BLK = ("plastic", "#1E2226")
BULB = ("light", "#FFE09E")


def build():
    parts = []
    # Weighted stepped circular base (200 mm dia x 36 mm at z=0) + push switch
    with s3d.facets(12):
        base_bot = s3d.at(s3d.material(s3d.cylinder("lamp_base", 200, 24), *EMERALD), y=80, z=0)
        base_top = s3d.at(s3d.material(s3d.cylinder("lamp_base_step", 136, 12), *EMERALD), y=80, z=24)
        parts.extend([base_bot, base_top])
    parts.append(s3d.at(s3d.material(s3d.box("base_switch", 14, 14, 10), *SWITCH_BLK), y=32, z=32))

    # Angled lower arm (z = 30..254)
    lower_arm = s3d.at(s3d.material(s3d.box("lower_arm", 18, 22, 240), *EMERALD), y=80, z=30, rx=-20)
    parts.append(lower_arm)

    # Upper arm (w=12 so no coplanar X plane with lower_arm w=18) connected via `arm_hinge`
    upper_arm = s3d.at(s3d.material(s3d.box("upper_arm", 12, 22, 240), *EMERALD), y=144, z=240, rx=58)
    parts.append(s3d.joint("arm_hinge", upper_arm, on=s3d.bbox(lower_arm, "+Z"), kind="revolute", axis="X", range=(-35, 35)))

    # 12-gon conical lamp shade enclosing glowing warm bulb on revolute joint `shade_hinge` (Y ~ -180..+180 = 360 mm)
    with s3d.facets(12):
        shade = s3d.at(s3d.material(s3d.cone("lamp_shade", 160, 116, d2=52), *EMERALD), y=-100, z=364)
        bulb = s3d.at(s3d.material(s3d.sphere("warm_bulb", 52), *BULB), y=-100, z=360)
        bulb_stem = s3d.at(s3d.material(s3d.cylinder("bulb_stem", 24, 60), *EMERALD), y=-100, z=400)
        shade_group = s3d.group("shade_assembly", shade, bulb, bulb_stem)
        parts.append(s3d.joint("shade_hinge", shade_group, on=s3d.bbox(upper_arm, "-Y+Z"), kind="revolute", axis="X", range=(-45, 45)))

    return s3d.assembly("tech_desk_lamp_architect", *parts)
