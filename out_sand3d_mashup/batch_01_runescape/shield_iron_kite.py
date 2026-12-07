"""Iron kiteshield with central steel ridge on timber stand (560x260x860mm)."""
import sand3d as s3d

FACE_MAT = ('steel', '#585E68')
RIM_MAT = ('steel', '#353940')
EMBLEM_MAT = ('oak', '#69482A')
STAND_MAT = ("oak", "#6E4A2B")


def build():
    parts = []
    # Armory display stand seated at z=0
    stand_base = s3d.chamfer(s3d.box("display_stand_base", 360, 240, 44), 8)
    stand_post = s3d.at(s3d.box("display_stand_post", 72, 64, 340), y=44, z=44)
    parts.extend([s3d.material(stand_base, *STAND_MAT), s3d.material(stand_post, *STAND_MAT)])
    upper = s3d.at(s3d.chamfer(s3d.box("shield_upper", 560, 38, 342), 12), y=-18, z=518)
    lower = s3d.at(s3d.cone("shield_lower", 560, 418, 40), y=-18, z=518, rx=180)
    cross_v = s3d.at(s3d.box("cross_v", 76, 22, 640), y=-44, z=160)
    cross_h = s3d.at(s3d.box("cross_h", 450, 22, 76), y=-44, z=538)
    parts.extend([s3d.material(upper, *FACE_MAT), s3d.material(lower, *FACE_MAT), s3d.material(cross_v, *EMBLEM_MAT), s3d.material(cross_h, *EMBLEM_MAT)])
    brow = s3d.at(s3d.box("shield_brow_rim", 576, 48, 32), y=-18, z=836)
    parts.append(s3d.material(brow, *RIM_MAT))
    # Rear leather grip handle
    grip = s3d.at(s3d.box("rear_grip", 36, 60, 160), y=18, z=420)
    parts.append(s3d.material(grip, *STAND_MAT))
    return s3d.assembly("shield_iron_kite", *parts)
