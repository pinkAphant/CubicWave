"""Classic tall blue-and-yellow Vault-Tec gear locker (520x520x1960mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#2B5282")
TRIM = ("painted_metal", "#E0B432")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 520, 520, 90), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_shell", 520, 520, 1870), *BODY), z=90))
    parts.append(s3d.at(s3d.material(s3d.box("top_trim", 532, 532, 44), *TRIM), z=1916))
    parts.append(s3d.at(s3d.material(s3d.box("door_1", 472, 24, 1800), *BODY), x=0, y=-270, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vents_1", 302, 16, 160), *STEEL), x=0, y=-280, z=1640))
    parts.append(s3d.at(s3d.material(s3d.box("handle_1", 26, 36, 120), *CHROME), x=188, y=-288, z=980))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_1", 452, 12, 64), *TRIM), x=0, y=-282, z=705))
    return s3d.assembly("vault_locker_classic_single", *parts)
