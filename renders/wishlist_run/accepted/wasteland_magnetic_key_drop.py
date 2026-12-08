"""Armored roadside key-drop & payment deposit box with slanted hooded chute."""
import sand3d as s3d

STEEL = ("steel", "#383C42")
BLUE = ("painted_metal", "#2E5A88")
DARK = ("steel", "#22252A")
LOCK = ("brass", "#C89B3C")

WIDTH = 360
DEPTH = 280
HEIGHT = 1180


def build():
    parts = []
    # Base flange plate seated at z=0
    base_plate = s3d.at(s3d.material(s3d.box("dropbox_base_plate", 360, 280, 24), *STEEL), z=0)
    parts.append(base_plate)

    # Armored lower vault (z=24..620)
    vault = s3d.at(s3d.material(s3d.box("dropbox_vault", 340, 260, 596), *STEEL), z=24)
    parts.append(vault)

    # Padlocked lower vault door + brass lock plate
    door = s3d.at(s3d.material(s3d.box("dropbox_vault_door", 240, 16, 420), *DARK), x=0, y=-134, z=80)
    lock = s3d.at(s3d.material(s3d.box("dropbox_vault_lock", 64, 20, 84), *LOCK), x=80, y=-140, z=260)
    parts.extend([door, lock])

    # Upper hooded drop chute (z=620..1180)
    chute_body = s3d.at(s3d.material(s3d.box("dropbox_chute_body", 340, 260, 420), *BLUE), z=620)
    chute_hood = s3d.at(s3d.material(s3d.box("dropbox_chute_hood", 360, 280, 140), *BLUE), z=1040)
    slot_baffle = s3d.at(s3d.material(s3d.box("dropbox_anti_fish_baffle", 220, 24, 48), *DARK), x=0, y=-134, z=920)
    parts.extend([chute_body, chute_hood, slot_baffle])

    return s3d.assembly("wasteland_magnetic_key_drop", *parts)
