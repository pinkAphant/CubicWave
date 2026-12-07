"""Triple-bay steel Vault-Tec barracks wardrobe locker bank (1480x520x1960mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#38587A")
TRIM = ("painted_metal", "#D8AE34")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 1480, 520, 90), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_shell", 1480, 520, 1870), *BODY), z=90))
    parts.append(s3d.at(s3d.material(s3d.box("top_trim", 1492, 532, 44), *TRIM), z=1916))
    parts.append(s3d.at(s3d.material(s3d.box("door_1", 461, 24, 1800), *BODY), x=-486, y=-270, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vents_1", 295, 16, 160), *STEEL), x=-486, y=-280, z=1640))
    parts.append(s3d.at(s3d.material(s3d.box("handle_1", 26, 36, 120), *CHROME), x=-304, y=-288, z=980))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_1", 441, 12, 64), *TRIM), x=-486, y=-282, z=705))
    parts.append(s3d.at(s3d.material(s3d.box("door_2", 461, 24, 1800), *BODY), x=-1, y=-270, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vents_2", 295, 16, 160), *STEEL), x=-1, y=-280, z=1640))
    parts.append(s3d.at(s3d.material(s3d.box("handle_2", 26, 36, 120), *CHROME), x=181, y=-288, z=980))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_2", 441, 12, 64), *TRIM), x=-1, y=-282, z=705))
    parts.append(s3d.at(s3d.material(s3d.box("door_3", 461, 24, 1800), *BODY), x=484, y=-270, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vents_3", 295, 16, 160), *STEEL), x=484, y=-280, z=1640))
    parts.append(s3d.at(s3d.material(s3d.box("handle_3", 26, 36, 120), *CHROME), x=666, y=-288, z=980))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_3", 441, 12, 64), *TRIM), x=484, y=-282, z=705))
    return s3d.assembly("vault_locker_barracks_triple", *parts)
