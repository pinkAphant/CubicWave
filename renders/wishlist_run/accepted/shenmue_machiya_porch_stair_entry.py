"""Charcoal yakisugi machiya porch with two timber steps and mailbox."""
import sand3d as s3d

YAKISUGI = ("walnut", "#262528")
SHOJI = ("light", "#f2ead8")
PINE = ("pine", "#c89b62")
BRASS = ("brass", "#d8a84e")
IRON = ("steel", "#34383e")


def build():
    parts = []
    # Two timber steps at z=0..120 and z=120..240
    parts.append(s3d.material(s3d.box("porch_step_lower", 950, 320, 120), *YAKISUGI))
    parts.append(s3d.at(s3d.material(s3d.box("porch_step_upper", 950, 320, 120), *YAKISUGI), y=280, z=120))
    # Main porch deck at z=240..320
    parts.append(s3d.at(s3d.material(s3d.box("porch_deck", 950, 460, 80), *YAKISUGI), y=670, z=240))
    # Shoji backing wall and timber posts
    parts.append(s3d.at(s3d.material(s3d.box("shoji_backing", 910, 40, 1040), *SHOJI), y=880, z=320))
    for sx in (-435, 435):
        parts.append(s3d.at(s3d.material(s3d.box(f"porch_post_{sx}", 80, 80, 1080), *YAKISUGI), x=sx, y=460, z=320))
    # Handrails on both sides
    for sx in (-435, 435):
        parts.append(s3d.at(s3d.material(s3d.box(f"handrail_{sx}", 48, 740, 48), *PINE), x=sx, y=670, z=820))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_post_f_{sx}", 48, 48, 500), *PINE), x=sx, y=460, z=320))
    # Real mailbox on right post
    parts.append(s3d.at(s3d.material(s3d.box("mailbox_body", 160, 220, 140), *IRON), x=435, y=460, z=868))
    parts.append(s3d.at(s3d.material(s3d.box("mailbox_flag", 16, 16, 80), *BRASS), x=523, y=460, z=920))
    return s3d.assembly("shenmue_machiya_porch_stair_entry", *parts)
