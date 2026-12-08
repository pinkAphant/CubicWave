"""Mossy Stone Golem Guardian Bust 840x780x1480 mm seated at z=0: weathered rock blocky torso and brow-heavy head with moss shoulders and glowing rune eyes."""
import sand3d as s3d

ROCK = ("rock", "#686E72")
MOSS = ("moss", "#467838")
EYE = ("light", "#48FF88")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.box("plinth", 840, 780, 220), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.box("torso", 620, 420, 620), *ROCK), z=220))
        parts.append(s3d.at(s3d.material(s3d.box("shoulder_moss_l", 220, 440, 160), *MOSS), x=-290, z=700))
        parts.append(s3d.at(s3d.material(s3d.box("shoulder_moss_r", 220, 440, 160), *MOSS), x=290, z=700))
        parts.append(s3d.at(s3d.material(s3d.box("head", 420, 380, 420), *ROCK), z=840))
        parts.append(s3d.at(s3d.material(s3d.box("brow", 460, 120, 90), *ROCK), y=-170, z=1140))
        parts.append(s3d.at(s3d.material(s3d.box("eye_l", 70, 30, 40), *EYE), x=-90, y=-195, z=1060))
        parts.append(s3d.at(s3d.material(s3d.box("eye_r", 70, 30, 40), *EYE), x=90, y=-195, z=1060))
        parts.append(s3d.at(s3d.material(s3d.box("crown_moss", 440, 400, 120), *MOSS), z=1260))
    return s3d.assembly("totem_stone_golem_bust", *parts)
