"""Bronze square legionary shield with riveted rim (560x260x780mm)."""
import sand3d as s3d

FACE_MAT = ('copper', '#9E6C3E')
RIM_MAT = ('brass', '#CFA64C')
EMBLEM_MAT = ('oak', '#6B4A2C')
STAND_MAT = ("oak", "#6E4A2B")


def build():
    parts = []
    # Armory display stand seated at z=0
    stand_base = s3d.chamfer(s3d.box("display_stand_base", 360, 240, 44), 8)
    stand_post = s3d.at(s3d.box("display_stand_post", 72, 64, 340), y=44, z=44)
    parts.extend([s3d.material(stand_base, *STAND_MAT), s3d.material(stand_post, *STAND_MAT)])
    body = s3d.at(s3d.chamfer(s3d.box("shield_body", 560, 38, 700), 10), y=-18, z=80)
    rim_t = s3d.at(s3d.box("rim_top", 578, 48, 30), y=-18, z=756)
    rim_b = s3d.at(s3d.box("rim_bot", 578, 48, 30), y=-18, z=78)
    emb = s3d.at(s3d.box("shield_emblem", 110, 24, 406), y=-44, z=227)
    parts.extend([s3d.material(body, *FACE_MAT), s3d.material(rim_t, *RIM_MAT), s3d.material(rim_b, *RIM_MAT), s3d.material(emb, *EMBLEM_MAT)])
    # Rear leather grip handle
    grip = s3d.at(s3d.box("rear_grip", 36, 60, 160), y=18, z=420)
    parts.append(s3d.material(grip, *STAND_MAT))
    return s3d.assembly("shield_bronze_square", *parts)
