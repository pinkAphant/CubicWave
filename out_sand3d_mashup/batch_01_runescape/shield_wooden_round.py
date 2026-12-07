"""Wooden round shield with iron boss on oak stand (640x260x740mm)."""
import sand3d as s3d

FACE_MAT = ('oak', '#7D5632')
RIM_MAT = ('steel', '#4A4F57')
EMBLEM_MAT = ('brass', '#C9A148')
STAND_MAT = ("oak", "#6E4A2B")


def build():
    parts = []
    # Armory display stand seated at z=0
    stand_base = s3d.chamfer(s3d.box("display_stand_base", 360, 240, 44), 8)
    stand_post = s3d.at(s3d.box("display_stand_post", 72, 64, 340), y=44, z=44)
    parts.extend([s3d.material(stand_base, *STAND_MAT), s3d.material(stand_post, *STAND_MAT)])
    with s3d.facets(24):
        disc = s3d.at(s3d.cylinder("shield_disc", 640, 36), y=-18, z=400, rx=90)
        rim = s3d.at(s3d.torus("shield_rim", 640, 28), y=-18, z=400, rx=90)
        boss = s3d.at(s3d.dome("shield_boss", 160, 68), y=-36, z=400, rx=-90)
        parts.extend([s3d.material(disc, *FACE_MAT), s3d.material(rim, *RIM_MAT), s3d.material(boss, *EMBLEM_MAT)])
    # Rear leather grip handle
    grip = s3d.at(s3d.box("rear_grip", 36, 60, 160), y=18, z=420)
    parts.append(s3d.material(grip, *STAND_MAT))
    return s3d.assembly("shield_wooden_round", *parts)
