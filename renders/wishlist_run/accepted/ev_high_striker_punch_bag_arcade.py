"""Stylized low-poly high striker (punch bag arcade) with suspended speed bag."""
import sand3d as s3d

RED_METAL = ("painted_metal", "#C82820")
STEEL = ("steel", "#383E45")
LEATHER = ("leather", "#222428")
LED = ("light", "#FF3B30")
CHROME = ("chrome", "#D0D6DC")

WIDTH = 820
DEPTH = 1180
HEIGHT = 2180


def build():
    parts = []
    # Arcade cabinet base seated at z=0
    base = s3d.at(s3d.material(s3d.box("arcade_console_base", 820, 620, 1080), *RED_METAL), y=280, z=0)
    parts.append(base)

    # Overhanging steel arm extending forward (-Y)
    arm_post = s3d.at(s3d.material(s3d.box("arcade_arm_post", 120, 120, 1100), *STEEL), y=280, z=1080)
    arm_boom = s3d.at(s3d.material(s3d.box("arcade_arm_boom", 100, 720, 90), *STEEL), y=-40, z=2090)
    parts.extend([arm_post, arm_boom])

    # Suspended leather speed bag + chrome striker rod
    with s3d.facets(8):
        bag = s3d.at(s3d.material(s3d.sphere("leather_speed_bag", 220), *LEATHER), y=-340, z=1620)
        cord = s3d.at(s3d.material(s3d.cylinder("bag_suspension_cord", 16, 380), *CHROME), y=-340, z=1840)
        striker = s3d.at(s3d.material(s3d.cylinder("striker_rod", 28, 1120), *CHROME), y=-340, z=980)
        parts.extend([bag, cord, striker])

    # LED score display on front of console base
    score = s3d.at(s3d.material(s3d.box("led_score_display", 420, 24, 180), *LED), y=-36, z=780)
    parts.append(score)

    return s3d.assembly("ev_high_striker_punch_bag_arcade", *parts)
