"""Bamboo and dark bronze covered front porch with two timber steps, handrail, and mailbox."""
import sand3d as s3d

BAMBOO = ("oak", "#b5a167")
BRONZE = ("steel", "#4a3d2e")
ROOF = ("painted_metal", "#38423d")
MAILBOX = ("painted_metal", "#2e4a5c")


def build():
    parts = []
    # Two timber steps at z=0..120 and z=120..240
    parts.append(s3d.material(s3d.box("porch_step_lower", 950, 320, 120), *BAMBOO))
    parts.append(s3d.at(s3d.material(s3d.box("porch_step_upper", 950, 320, 120), *BAMBOO), y=300, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("porch_deck", 950, 460, 120), *BAMBOO), y=680, z=120))

    # Handrails on both sides
    for side, sx in [("left", -445), ("right", 445)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"handrail_post_f_{side}", 44, 44, 720), *BRONZE), x=sx, y=500, z=240))
        parts.append(s3d.at(s3d.material(s3d.box(f"handrail_post_b_{side}", 44, 44, 720), *BRONZE), x=sx, y=860, z=240))
        parts.append(s3d.at(s3d.material(s3d.box(f"handrail_top_{side}", 44, 400, 40), *BRONZE), x=sx, y=680, z=920))

    # Covered porch roof on 4 posts
    for sx in [-445, 445]:
        for sy in [500, 860]:
            parts.append(s3d.at(s3d.material(s3d.box(f"roof_post_{sx}_{sy}", 56, 56, 1040), *BRONZE), x=sx, y=sy, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("porch_roof", 950, 620, 60), *ROOF), y=680, z=1280))

    # Real mailbox on post beside porch
    parts.append(s3d.at(s3d.material(s3d.box("mailbox_post", 60, 60, 820), *BRONZE), x=340, y=320, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("mailbox_box", 160, 260, 140), *MAILBOX), x=340, y=320, z=1060))

    return s3d.assembly("shenmue_tea_porch_stair_entry", *parts)
