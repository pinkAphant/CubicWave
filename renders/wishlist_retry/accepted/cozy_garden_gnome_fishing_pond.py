"""Seated garden gnome holding a miniature bamboo fishing rod (240x210x320 mm)."""
import sand3d as s3d

CERAMIC_BLUE = ("ceramic", "#2357A8")
CERAMIC_RED = ("ceramic", "#D42626")
SKIN = ("ceramic", "#E8B898")
ROCK = ("rock", "#7A7E86")
PINE = ("pine", "#C6935A")


def build():
    parts = []
    with s3d.facets(8):
        stump = s3d.at(s3d.material(s3d.cylinder("mossy_stump_seat", 150, 110), *ROCK), x=0, y=20, z=0)
        parts.append(stump)
        body = s3d.at(s3d.material(s3d.cone("gnome_body", 130, 130, d2=90), *CERAMIC_BLUE), x=0, y=20, z=100)
        beard = s3d.at(s3d.material(s3d.cone("gnome_beard", 70, 80, d2=10), *SKIN), x=0, y=-15, z=150)
        head = s3d.at(s3d.material(s3d.sphere("gnome_head", 68), *SKIN), x=0, y=-10, z=200)
        hat = s3d.at(s3d.material(s3d.cone("gnome_hat", 80, 110, d2=0), *CERAMIC_RED), x=0, y=-5, z=210)
        parts.extend([body, beard, head, hat])
        # Arms holding fishing rod forward
        arm_l = s3d.at(s3d.material(s3d.cylinder("arm_l", 26, 70), *CERAMIC_BLUE), x=-42, y=-10, z=170, rx=60)
        arm_r = s3d.at(s3d.material(s3d.cylinder("arm_r", 26, 70), *CERAMIC_BLUE), x=42, y=-10, z=170, rx=60)
        parts.extend([arm_l, arm_r])
        # Bamboo fishing pole + line
        pole = s3d.at(s3d.material(s3d.cylinder("fishing_pole", 12, 220), *PINE), x=0, y=-40, z=160, rx=65)
        line = s3d.at(s3d.material(s3d.cylinder("fishing_line", 10, 120), *SKIN), x=0, y=-140, z=160)
        parts.extend([pole, line])
    return s3d.assembly("cozy_garden_gnome_fishing_pond", *parts)
