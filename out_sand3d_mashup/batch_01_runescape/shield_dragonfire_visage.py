"""Dragonfire shield with sculpted crimson visage and glowing eyes (620x280x880mm)."""
import sand3d as s3d

FACE_MAT = ('painted_metal', '#8F2222')
RIM_MAT = ('steel', '#363338')
EMBLEM_MAT = ('light', '#FF6B1A')
STAND_MAT = ("oak", "#6E4A2B")


def build():
    parts = []
    # Armory display stand seated at z=0
    stand_base = s3d.chamfer(s3d.box("display_stand_base", 360, 240, 44), 8)
    stand_post = s3d.at(s3d.box("display_stand_post", 72, 64, 340), y=44, z=44)
    parts.extend([s3d.material(stand_base, *STAND_MAT), s3d.material(stand_post, *STAND_MAT)])
    upper = s3d.at(s3d.chamfer(s3d.box("df_upper", 580, 46, 360), 18), y=-18, z=440)
    lower = s3d.at(s3d.cone("df_lower", 540, 360, 60), y=-18, z=440, rx=180)
    snout = s3d.at(s3d.chamfer(s3d.box("dragon_snout", 180, 96, 220), 16), y=-64, z=410)
    parts.extend([s3d.material(upper, *FACE_MAT), s3d.material(lower, *FACE_MAT), s3d.material(snout, *RIM_MAT)])
    for i, sx in enumerate((-1, 1)):
        horn = s3d.at(s3d.cone("dragon_horn_%d" % i, 64, 180, 12), x=sx * 210, y=-44, z=720, ry=sx * 28)
        eye = s3d.at(s3d.sphere("dragon_eye_%d" % i, 44), x=sx * 82, y=-92, z=560)
        parts.extend([s3d.material(horn, *RIM_MAT), s3d.material(eye, *EMBLEM_MAT)])
    # Rear leather grip handle
    grip = s3d.at(s3d.box("rear_grip", 36, 60, 160), y=18, z=420)
    parts.append(s3d.material(grip, *STAND_MAT))
    return s3d.assembly("shield_dragonfire_visage", *parts)
