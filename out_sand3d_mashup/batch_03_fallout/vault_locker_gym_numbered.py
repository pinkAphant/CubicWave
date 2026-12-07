"""Weathered mint-green pre-war gym four-tier locker bank (1360x480x1880mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#5A7868")
TRIM = ("painted_metal", "#343A38")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 1360, 480, 90), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_shell", 1360, 480, 1790), *BODY), z=90))
    parts.append(s3d.at(s3d.material(s3d.box("top_trim", 1372, 492, 44), *TRIM), z=1836))
    parts.append(s3d.at(s3d.material(s3d.box("door_1", 421, 24, 1720), *BODY), x=-446, y=-250, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vents_1", 269, 16, 160), *STEEL), x=-446, y=-260, z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("handle_1", 26, 36, 120), *CHROME), x=-284, y=-268, z=940))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_1", 401, 12, 64), *TRIM), x=-446, y=-262, z=676))
    parts.append(s3d.at(s3d.material(s3d.box("door_2", 421, 24, 1720), *BODY), x=-1, y=-250, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vents_2", 269, 16, 160), *STEEL), x=-1, y=-260, z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("handle_2", 26, 36, 120), *CHROME), x=161, y=-268, z=940))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_2", 401, 12, 64), *TRIM), x=-1, y=-262, z=676))
    parts.append(s3d.at(s3d.material(s3d.box("door_3", 421, 24, 1720), *BODY), x=444, y=-250, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vents_3", 269, 16, 160), *STEEL), x=444, y=-260, z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("handle_3", 26, 36, 120), *CHROME), x=606, y=-268, z=940))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_3", 401, 12, 64), *TRIM), x=444, y=-262, z=676))
    return s3d.assembly("vault_locker_gym_numbered", *parts)
