"""Muck Big-Chunk Boss Shrine 960x920x1860 mm seated at z=0: blocky rock stepped pedestal supporting a broad-shouldered stone golem statue with glowing orange core crystal."""
import sand3d as s3d

ROCK = ("rock", "#5A5E64")
ROCK_DARK = ("rock", "#42464C")
EMBER = ("light", "#FF6822")


def build():
    parts = []
    # Stepped rock pedestal (960 x 920 x 420)
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_step_1", 960, 920, 220), *ROCK_DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_step_2", 780, 740, 200), *ROCK), z=220))

    # Broad-shouldered stone golem statue (z = 420 .. 1860)
    parts.append(s3d.at(s3d.material(s3d.box("golem_leg_l", 160, 200, 420), *ROCK), x=-150, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("golem_leg_r", 160, 200, 420), *ROCK), x=150, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("golem_torso", 480, 300, 520), *ROCK), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("golem_shoulder_l", 180, 260, 220), *ROCK_DARK), x=-330, z=1140))
    parts.append(s3d.at(s3d.material(s3d.box("golem_shoulder_r", 180, 260, 220), *ROCK_DARK), x=330, z=1140))
    parts.append(s3d.at(s3d.material(s3d.box("golem_head", 240, 240, 240), *ROCK), z=1360))
    parts.append(s3d.at(s3d.material(s3d.box("golem_crown", 280, 280, 260), *ROCK_DARK), z=1600))

    # Glowing orange core crystal embedded in chest
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("ember_core", 180), *EMBER), y=-150, z=1100))

    return s3d.assembly("totem_muck_chunk_statue", *parts)
