"""Wide-winged soaring harbor seagull in a clean low-poly coastal glide (1120x460x210mm)."""
import sand3d as s3d

WHITE = ("fabric", "#F4F2EC")
GULL_GREY = ("ceramic", "#9EA4AA")
TIP_BLK = ("velvet", "#202226")
FOOT_ORG = ("plastic", "#E57E24")
BEAK_YLW = ("glossy_plastic", "#E8B923")


def build():
    parts = []
    # White streamlined torpedo torso (y=-130..+160, z=36..120)
    parts.append(s3d.at(s3d.material(s3d.box("gull_torso", 96, 290, 84), *WHITE), y=15, z=36))

    # Tucked orange feet seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("tucked_feet", 44, 60, 44), *FOOT_ORG), y=-50, z=0))

    # Square fanned white tail blade
    parts.append(s3d.at(s3d.material(s3d.box("tail_blade", 130, 110, 16), *WHITE), y=-170, z=60))

    # Long narrow M-bent gull wings (1120 mm span, 210 mm max Z, grey inner -> black outer tips)
    parts.append(s3d.at(s3d.material(s3d.box("wing_inner_l", 270, 140, 24), *GULL_GREY), x=-140, y=24, z=76))
    parts.append(s3d.at(s3d.material(s3d.box("wing_inner_r", 270, 140, 24), *GULL_GREY), x=140, y=24, z=76))
    parts.append(s3d.at(s3d.material(s3d.box("wing_step_l", 50, 96, 116), *GULL_GREY), x=-255, y=10, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wing_step_r", 50, 96, 116), *GULL_GREY), x=255, y=10, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wing_outer_l", 320, 96, 24), *TIP_BLK), x=-400, y=0, z=186))
    parts.append(s3d.at(s3d.material(s3d.box("wing_outer_r", 320, 96, 24), *TIP_BLK), x=400, y=0, z=186))

    # Outstretched white head & bright yellow hooked beak (y = -210..+245 = 455 mm)
    parts.append(s3d.at(s3d.material(s3d.box("gull_head", 60, 74, 56), *WHITE), y=170, z=66))
    parts.append(s3d.at(s3d.material(s3d.wedge("gull_beak", 24, 34, 26, top=0), *BEAK_YLW), y=218, z=76))

    return s3d.assembly("wild_seagull_gliding", *parts)
