"""Eastern-bloc yellow locked roadside postbox mounted on twin rusted angle-iron legs (420x260x1380 mm)."""
import sand3d as s3d

POST_YEL = ("painted_metal", "#C89B2E")
LEG_RUST = ("steel", "#5A4438")
DARK = ("steel", "#2A2D30")


def build():
    parts = []
    for sx in (-155, 155):
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}", 42, 42, 920), *LEG_RUST), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("post_box", 400, 230, 440), *POST_YEL), z=900))
    parts.append(s3d.at(s3d.material(s3d.box("rain_hood", 425, 265, 34), *POST_YEL), z=1340, rx=10))
    parts.append(s3d.at(s3d.material(s3d.box("mail_slot", 260, 24, 34), *DARK), y=-120, z=1250))
    parts.append(s3d.at(s3d.material(s3d.box("lock_plate", 56, 16, 72), *DARK), x=120, y=-118, z=1040))
    asm = s3d.assembly("roadside_mailbox_eastern_postbox", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
