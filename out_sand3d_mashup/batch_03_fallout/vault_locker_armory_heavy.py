"""Heavy-bolted twin-door military armory weapon locker (1040x580x2020mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#48543E")
TRIM = ("painted_metal", "#2A2E28")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 1040, 580, 90), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_shell", 1040, 580, 1930), *BODY), z=90))
    parts.append(s3d.at(s3d.material(s3d.box("top_trim", 1052, 592, 44), *TRIM), z=1976))
    parts.append(s3d.at(s3d.material(s3d.box("door_1", 484, 24, 1860), *BODY), x=-254, y=-300, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vents_1", 309, 16, 160), *STEEL), x=-254, y=-310, z=1700))
    parts.append(s3d.at(s3d.material(s3d.box("handle_1", 26, 36, 120), *CHROME), x=-60, y=-318, z=1010))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_1", 464, 12, 64), *TRIM), x=-254, y=-312, z=727))
    parts.append(s3d.at(s3d.material(s3d.box("door_2", 484, 24, 1860), *BODY), x=254, y=-300, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vents_2", 309, 16, 160), *STEEL), x=254, y=-310, z=1700))
    parts.append(s3d.at(s3d.material(s3d.box("handle_2", 26, 36, 120), *CHROME), x=448, y=-318, z=1010))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_2", 464, 12, 64), *TRIM), x=254, y=-312, z=727))
    return s3d.assembly("vault_locker_armory_heavy", *parts)
