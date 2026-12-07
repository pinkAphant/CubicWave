"""Yellow twin-door radiation-suit and hazmat storage cabinet (1080x580x1980mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#D6A426")
TRIM = ("painted_metal", "#26282C")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 1080, 580, 90), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_shell", 1080, 580, 1890), *BODY), z=90))
    parts.append(s3d.at(s3d.material(s3d.box("top_trim", 1092, 592, 44), *TRIM), z=1936))
    parts.append(s3d.at(s3d.material(s3d.box("door_1", 504, 24, 1820), *BODY), x=-264, y=-300, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vents_1", 322, 16, 160), *STEEL), x=-264, y=-310, z=1660))
    parts.append(s3d.at(s3d.material(s3d.box("handle_1", 26, 36, 120), *CHROME), x=-60, y=-318, z=990))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_1", 484, 12, 64), *TRIM), x=-264, y=-312, z=712))
    parts.append(s3d.at(s3d.material(s3d.box("door_2", 504, 24, 1820), *BODY), x=264, y=-300, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vents_2", 322, 16, 160), *STEEL), x=264, y=-310, z=1660))
    parts.append(s3d.at(s3d.material(s3d.box("handle_2", 26, 36, 120), *CHROME), x=468, y=-318, z=990))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_2", 484, 12, 64), *TRIM), x=264, y=-312, z=712))
    return s3d.assembly("vault_locker_hazmat_cabinet", *parts)
