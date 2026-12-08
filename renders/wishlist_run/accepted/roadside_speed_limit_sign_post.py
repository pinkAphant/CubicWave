"""Rectangular speed limit highway sign on perforated steel post."""
import sand3d as s3d

STEEL = ("steel", "#9AA2AA")
WHITE = ("painted_metal", "#EAE8E0")
DARK = ("painted_metal", "#222428")


def build():
    parts = []
    # Perforated square steel post seated at z=0
    post = s3d.at(s3d.material(s3d.box("speed_sign_post", 60, 60, 2240), *STEEL), z=0)
    parts.append(post)

    # White sign plate with dark border frame
    plate = s3d.at(s3d.material(s3d.box("speed_sign_plate", 620, 16, 420), *WHITE), y=-38, z=1820)
    border = s3d.at(s3d.material(s3d.box("speed_sign_border", 620, 10, 420), *DARK), y=-46, z=1820)
    parts.extend([plate, border])

    return s3d.assembly("roadside_speed_limit_sign_post", *parts)
