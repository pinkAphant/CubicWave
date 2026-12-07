"""Enclave obsidian-steel armored tactical equipment locker (980x580x2040mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#24282E")
TRIM = ("painted_metal", "#4A525C")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 980, 580, 90), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_shell", 980, 580, 1950), *BODY), z=90))
    parts.append(s3d.at(s3d.material(s3d.box("top_trim", 992, 592, 44), *TRIM), z=1996))
    parts.append(s3d.at(s3d.material(s3d.box("door_1", 454, 24, 1880), *BODY), x=-239, y=-300, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vents_1", 290, 16, 160), *STEEL), x=-239, y=-310, z=1720))
    parts.append(s3d.at(s3d.material(s3d.box("handle_1", 26, 36, 120), *CHROME), x=-60, y=-318, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_1", 434, 12, 64), *TRIM), x=-239, y=-312, z=734))
    parts.append(s3d.at(s3d.material(s3d.box("door_2", 454, 24, 1880), *BODY), x=239, y=-300, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vents_2", 290, 16, 160), *STEEL), x=239, y=-310, z=1720))
    parts.append(s3d.at(s3d.material(s3d.box("handle_2", 26, 36, 120), *CHROME), x=418, y=-318, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_2", 434, 12, 64), *TRIM), x=239, y=-312, z=734))
    return s3d.assembly("vault_locker_enclave_tactical", *parts)
