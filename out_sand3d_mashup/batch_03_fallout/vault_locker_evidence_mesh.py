"""Dark-steel security bay evidence and confiscated gear locker (960x540x1920mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#3A4048")
TRIM = ("painted_metal", "#B8422C")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 960, 540, 90), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_shell", 960, 540, 1830), *BODY), z=90))
    parts.append(s3d.at(s3d.material(s3d.box("top_trim", 972, 552, 44), *TRIM), z=1876))
    parts.append(s3d.at(s3d.material(s3d.box("door_1", 444, 24, 1760), *BODY), x=-234, y=-280, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vents_1", 284, 16, 160), *STEEL), x=-234, y=-290, z=1600))
    parts.append(s3d.at(s3d.material(s3d.box("handle_1", 26, 36, 120), *CHROME), x=-60, y=-298, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_1", 424, 12, 64), *TRIM), x=-234, y=-292, z=691))
    parts.append(s3d.at(s3d.material(s3d.box("door_2", 444, 24, 1760), *BODY), x=234, y=-280, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vents_2", 284, 16, 160), *STEEL), x=234, y=-290, z=1600))
    parts.append(s3d.at(s3d.material(s3d.box("handle_2", 26, 36, 120), *CHROME), x=408, y=-298, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_2", 424, 12, 64), *TRIM), x=234, y=-292, z=691))
    return s3d.assembly("vault_locker_evidence_mesh", *parts)
