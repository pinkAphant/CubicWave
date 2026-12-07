"""Runite kiteshield with gilded heraldic trim (600x260x900mm)."""
import sand3d as s3d

FACE_MAT = ('painted_metal', '#3CA3B8')
RIM_MAT = ('brass', '#E0B94E')
EMBLEM_MAT = ('steel', '#304854')
STAND_MAT = ("oak", "#6E4A2B")


def build():
    parts = []
    # Armory display stand seated at z=0
    stand_base = s3d.chamfer(s3d.box("display_stand_base", 360, 240, 44), 8)
    stand_post = s3d.at(s3d.box("display_stand_post", 72, 64, 340), y=44, z=44)
    parts.extend([s3d.material(stand_base, *STAND_MAT), s3d.material(stand_post, *STAND_MAT)])
    upper = s3d.at(s3d.chamfer(s3d.box("shield_upper", 600, 38, 360), 12), y=-18, z=540)
    lower = s3d.at(s3d.cone("shield_lower", 600, 440, 40), y=-18, z=540, rx=180)
    cross_v = s3d.at(s3d.box("cross_v", 76, 22, 680), y=-44, z=160)
    cross_h = s3d.at(s3d.box("cross_h", 490, 22, 76), y=-44, z=560)
    parts.extend([s3d.material(upper, *FACE_MAT), s3d.material(lower, *FACE_MAT), s3d.material(cross_v, *EMBLEM_MAT), s3d.material(cross_h, *EMBLEM_MAT)])
    brow = s3d.at(s3d.box("shield_brow_rim", 616, 48, 32), y=-18, z=876)
    parts.append(s3d.material(brow, *RIM_MAT))
    # Rear leather grip handle
    grip = s3d.at(s3d.box("rear_grip", 36, 60, 160), y=18, z=420)
    parts.append(s3d.material(grip, *STAND_MAT))
    return s3d.assembly("shield_rune_kiteshield", *parts)
