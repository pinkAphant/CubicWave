"""Covered postwar concrete front porch with timber steps and mailbox."""
import sand3d as s3d

CONCRETE = ("concrete", "#9a9b97")
RUST = ("painted_metal", "#8f3d2e")
PINE = ("pine", "#b88a55")
MAILBOX = ("painted_metal", "#46545c")


def build():
    parts = []
    # Two timber steps (1400 wide x 1100 deep x 1400 high)
    parts.append(s3d.at(s3d.material(s3d.box("step_lower", 1400, 1100, 160), *PINE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("step_upper", 1400, 720, 160), *PINE), y=190, z=160))
    # Covered concrete porch deck & rust-red steel roof canopy
    parts.append(s3d.at(s3d.material(s3d.box("porch_deck", 1400, 720, 120), *CONCRETE), y=190, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_roof", 1400, 1100, 120), *RUST), z=1280))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_post_l", 90, 90, 840), *RUST), x=-620, y=-470, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_post_r", 90, 90, 840), *RUST), x=620, y=-470, z=440))
    # Handrail on left side
    parts.append(s3d.at(s3d.material(s3d.box("handrail_post", 60, 60, 760), *RUST), x=-640, y=-420, z=160))
    parts.append(s3d.at(s3d.material(s3d.box("handrail_bar", 60, 680, 60), *RUST), x=-640, y=-80, z=920))
    # Real mailbox on post
    parts.append(s3d.at(s3d.material(s3d.box("mailbox_post", 70, 70, 720), *PINE), x=520, y=-420, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("mailbox_box", 180, 320, 160), *MAILBOX), x=520, y=-420, z=1160))
    asm = s3d.assembly("shenmue_conc_porch_stair_entry", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
