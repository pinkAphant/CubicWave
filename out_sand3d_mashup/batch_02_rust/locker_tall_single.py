"""Tall single-bay personal combat gear locker with sloped dust top 620x580x2060 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#485844")
STEEL = ("steel", "#383D43")
HANDLE = ("chrome", "#B4BCC4")
LED = ("light", "#34E860")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 620, 580, 80), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_body", 620, 580, 1820), *BODY), z=80))
    parts.append(s3d.at(s3d.material(s3d.wedge("sloped_top", 620, 580, 160), *BODY), z=1900))
    parts.append(s3d.at(s3d.material(s3d.box("handle", 26, 40, 140), *HANDLE), x=230, y=-310, z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("lock_led", 36, 14, 24), *LED), x=230, y=-300, z=1220))
    return s3d.assembly("locker_tall_single", *parts)
