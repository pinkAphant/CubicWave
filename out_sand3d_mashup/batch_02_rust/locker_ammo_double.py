"""Heavy double-door steel munitions cabinet with warning stripes 1180x620x1840 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#4A5646")
STEEL = ("steel", "#34393E")
WARN = ("painted_metal", "#D6A428")
LED = ("light", "#FF4238")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 1180, 620, 90), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_body", 1180, 590, 1750), *BODY), y=15, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("door_l", 570, 36, 1690), *BODY), x=-293, y=-292, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("door_r", 570, 36, 1690), *BODY), x=293, y=-292, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("warn_band", 1120, 18, 120), *WARN), y=-316, z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("lock_led", 40, 14, 24), *LED), x=60, y=-322, z=1080))
    return s3d.assembly("locker_ammo_double", *parts)
