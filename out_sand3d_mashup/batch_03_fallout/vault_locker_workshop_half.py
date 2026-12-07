"""Rusted-steel half-height wasteland workshop tool locker (620x540x1180mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#744A36")
TRIM = ("painted_metal", "#3E4246")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 620, 540, 90), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_shell", 620, 540, 1090), *BODY), z=90))
    parts.append(s3d.at(s3d.material(s3d.box("top_trim", 632, 552, 44), *TRIM), z=1136))
    parts.append(s3d.at(s3d.material(s3d.box("door_1", 572, 24, 1020), *BODY), x=0, y=-280, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vents_1", 366, 16, 160), *STEEL), x=0, y=-290, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("handle_1", 26, 36, 120), *CHROME), x=238, y=-298, z=590))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_1", 552, 12, 64), *TRIM), x=0, y=-292, z=424))
    return s3d.assembly("vault_locker_workshop_half", *parts)
