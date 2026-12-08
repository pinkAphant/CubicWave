"""Bone Necromancy Pulpit with skeletal ribcage supports and glowing rune scroll."""
import sand3d as s3d

ROCK_MAT = ('rock', '#2A2C32')
BONE_MAT = ('plastic', '#DFD8C8')
RUNE_MAT = ('light', '#58FF48')

WIDTH = 700
DEPTH = 600
HEIGHT = 1360


def build():
    parts = []
    # Obsidian plinth seated at z=0
    plinth = s3d.at(s3d.material(s3d.box('lectern_plinth', WIDTH, DEPTH, 120), *ROCK_MAT), z=0)
    parts.append(plinth)

    # Twin skeletal ribcage-style bone column supports
    with s3d.facets(8):
        for side, sx in [('left', -220), ('right', 220)]:
            col = s3d.at(s3d.material(s3d.cylinder(f'bone_column_{side}', 64, 960), *BONE_MAT), x=sx, z=120)
            parts.append(col)
            for rz in [320, 560, 800]:
                rib = s3d.at(s3d.material(s3d.box(f'rib_{side}_{rz}', 140, 140, 36), *BONE_MAT), x=sx, z=rz)
                parts.append(rib)

    # Slanted bone desk
    desk = s3d.at(s3d.material(s3d.box('bone_desk', 620, 460, 44), *BONE_MAT), z=1080, rx=-22)
    parts.append(desk)

    # Glowing green rune scroll & book on desk
    scroll = s3d.at(s3d.material(s3d.box('rune_scroll', 360, 260, 24), *RUNE_MAT), z=1120, rx=-22)
    parts.append(scroll)

    return s3d.assembly('spell_lectern_bone_necromancy', *parts)
