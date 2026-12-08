"""Dungeon Stone Lever Pedestal 480x480x1060 mm seated at z=0: chamfered rock box, slotted steel gear plate, tall oak pull lever."""
import sand3d as s3d

ROCK = ("rock", "#686C72")
STEEL = ("steel", "#343840")
OAK = ("oak", "#7A5230")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.box("pedestal_base", 480, 480, 120), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.box("pedestal_shaft", 300, 300, 620), *ROCK), z=120))
        parts.append(s3d.at(s3d.material(s3d.box("pedestal_cap", 420, 420, 90), *ROCK), z=740))
        parts.append(s3d.at(s3d.material(s3d.box("gear_plate", 260, 260, 30), *STEEL), z=830))
        parts.append(s3d.at(s3d.material(s3d.box("slot_l", 30, 180, 40), *STEEL), x=-60, z=820))
        parts.append(s3d.at(s3d.material(s3d.box("slot_r", 30, 180, 40), *STEEL), x=60, z=820))
        parts.append(s3d.at(s3d.material(s3d.box("lever_arm", 36, 36, 220), *OAK), x=110, z=850))
        parts.append(s3d.at(s3d.material(s3d.sphere("lever_knob", 70), *OAK), x=110, z=1020))
    return s3d.assembly("crypt_stone_lever_pedestal", *parts)
