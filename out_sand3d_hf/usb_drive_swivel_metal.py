import sand3d as s3d

PLASTIC = ("plastic", "#2C3038")
CHROME = ("chrome", "#D4DAE0")
STEEL = ("brushed_steel", "#B6BEC6")

LENGTH = 56
WIDTH = 18
HEIGHT = 14


def build():
    core = s3d.at(s3d.material(s3d.box("swivel_core_body", 44, 10, 14), *PLASTIC), x=-6, z=0)
    tongue = s3d.at(s3d.material(s3d.box("usb_a_chrome_tongue", 12, 12, 10), *CHROME), x=22, z=2)
    u_profile = s3d.poly([(-24, -9), (20, -9), (20, -5), (-20, -5), (-20, 5), (20, 5), (20, 9), (-24, 9)])
    shield = s3d.at(s3d.material(s3d.extrude("rotating_u_shield", u_profile, 10), *STEEL), z=2)
    s3d.joint("usb_swivel_clip", shield, on=s3d.bbox(core, "-X"), kind="revolute", axis="Z", range=(0, 180))
    return s3d.assembly("usb_drive_swivel_metal", core, tongue, shield)
