"""Muck Boss Guardian Totem Pillar 1040x1040x2250 mm seated at z=0: stacked rock face blocks, glowing orange eye sockets, and mossy oak cross-totem arms."""
import sand3d as s3d

ROCK = ("rock", "#6E7278")
EYE = ("light", "#FF8822")
OAK = ("oak", "#6C4E32")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("guardian_plinth", 1040, 220), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("guardian_base", 760, 520), *ROCK), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("guardian_chest", 680, 620), *ROCK), z=740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("guardian_head", 560, 420), *ROCK), z=1360))
        parts.append(s3d.at(s3d.material(s3d.cylinder("guardian_crown", 420, 470), *ROCK), z=1780))
        parts.append(s3d.at(s3d.material(s3d.sphere("guardian_eye_l", 90), *EYE), x=-130, y=-250, z=1560))
        parts.append(s3d.at(s3d.material(s3d.sphere("guardian_eye_r", 90), *EYE), x=130, y=-250, z=1560))
        parts.append(s3d.at(s3d.material(s3d.box("guardian_arm_l", 320, 220, 220), *OAK), x=-420, z=1040))
        parts.append(s3d.at(s3d.material(s3d.box("guardian_arm_r", 320, 220, 220), *OAK), x=420, z=1040))
    return s3d.assembly("rpg_obelisk_muck_guardian", *parts)
