"""Seated garden gnome holding a miniature bamboo fishing rod (240x210x320 mm)."""
import sand3d as s3d

CERAMIC = ("ceramic", "#2357A8")
HAT_RED = ("ceramic", "#D42626")
ROCK = ("rock", "#7A7E86")
PINE = ("pine", "#C6935A")
SKIN = ("ceramic", "#E8B898")
BEARD = ("ceramic", "#F0F0EC")


def build():
    parts = []
    with s3d.facets(8):
        stump = s3d.at(s3d.material(s3d.cylinder("mossy_stump_seat", 150, 110), *ROCK), x=0, y=20, z=0)
        parts.append(stump)
        body = s3d.at(s3d.material(s3d.cone("gnome_body", 130, 130, d2=80), *CERAMIC), x=0, y=20, z=100)
        parts.append(body)
        beard = s3d.at(s3d.material(s3d.cone("pointed_beard", 70, 90, d2=10), *BEARD), x=0, y=-25, z=140)
        parts.append(beard)
        head = s3d.at(s3d.material(s3d.sphere("gnome_head", 64), *SKIN), x=0, y=-10, z=200)
        parts.append(head)
        hat = s3d.at(s3d.material(s3d.cone("pointed_hat", 80, 110, d2=10), *HAT_RED), x=0, y=-10, z=220)
        parts.append(hat)
        # Arm holding fishing rod
        arm = s3d.at(s3d.material(s3d.cylinder("fishing_arm", 28, 90), *CERAMIC), x=55, y=-10, z=160, ry=-45)
        parts.append(arm)
        rod = s3d.at(s3d.material(s3d.cylinder("bamboo_fishing_pole", 12, 240), *PINE), x=90, y=-10, z=140, ry=25)
        parts.append(rod)
    return s3d.assembly("cozy_garden_gnome_fishing_pond", *parts)
