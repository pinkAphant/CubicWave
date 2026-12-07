"""TzHaar Toktz-ket-xil obsidian jagged shield with magma core (640x280x840mm)."""
import sand3d as s3d

FACE_MAT = ('rock', '#2B272E')
RIM_MAT = ('steel', '#4A434F')
EMBLEM_MAT = ('light', '#FF4C1A')
STAND_MAT = ("oak", "#6E4A2B")


def build():
    parts = []
    # Armory display stand seated at z=0
    stand_base = s3d.chamfer(s3d.box("display_stand_base", 360, 240, 44), 8)
    stand_post = s3d.at(s3d.box("display_stand_post", 72, 64, 340), y=44, z=44)
    parts.extend([s3d.material(stand_base, *STAND_MAT), s3d.material(stand_post, *STAND_MAT)])
    with s3d.facets(6):
        hex_body = s3d.at(s3d.cylinder("obs_hex", 580, 44), y=-18, z=460, rx=90)
        core = s3d.at(s3d.cylinder("obs_magma_core", 180, 56), y=-24, z=460, rx=90)
        parts.extend([s3d.material(hex_body, *FACE_MAT), s3d.material(core, *EMBLEM_MAT)])
    for i in range(6):
        sp = s3d.at(s3d.cone("obs_spike_%d" % i, 64, 130, 8), y=-20, z=460, rx=90, rz=i * 60)
        parts.append(s3d.material(sp, *RIM_MAT))
    # Rear leather grip handle
    grip = s3d.at(s3d.box("rear_grip", 36, 60, 160), y=18, z=420)
    parts.append(s3d.material(grip, *STAND_MAT))
    return s3d.assembly("shield_obsidian_toktz", *parts)
