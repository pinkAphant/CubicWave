"""White-enamel Vault medical-bay first-aid supply locker (680x460x1680mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#DCE0DC")
TRIM = ("painted_metal", "#B83028")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 680, 460, 90), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_shell", 680, 460, 1590), *BODY), z=90))
    parts.append(s3d.at(s3d.material(s3d.box("top_trim", 692, 472, 44), *TRIM), z=1636))
    parts.append(s3d.at(s3d.material(s3d.box("door_1", 632, 24, 1520), *BODY), x=0, y=-240, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vents_1", 404, 16, 160), *STEEL), x=0, y=-250, z=1360))
    parts.append(s3d.at(s3d.material(s3d.box("handle_1", 26, 36, 120), *CHROME), x=268, y=-258, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("stripe_1", 612, 12, 64), *TRIM), x=0, y=-252, z=604))
    return s3d.assembly("vault_locker_first_aid_stand", *parts)
