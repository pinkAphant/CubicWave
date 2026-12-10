"""Shenmue harbor_tin porch stair entry with mailbox at z=0 (950x1100x1400 mm)."""
import sand3d as s3d

TIN = ("painted_metal", "#8C969E")
TEAL = ("painted_metal", "#3B7A75")
WOOD = ("oak", "#7A5430")
MAILBOX = ("painted_metal", "#4A6FA5")


def build():
    parts = []
    # Two timber steps at z=0..180
    parts.append(s3d.material(s3d.box("step_lower", 950, 320, 90), *WOOD))
    parts.append(s3d.at(s3d.material(s3d.box("step_upper", 950, 320, 90), *WOOD), y=280, z=90))
    # Porch deck + handrails
    parts.append(s3d.at(s3d.material(s3d.box("porch_deck", 950, 460, 90), *TEAL), y=670, z=180))
    for sx in (-445, 445):
        parts.append(s3d.at(s3d.material(s3d.box(f"post_f_{sx}", 60, 60, 1130), *WOOD), x=sx, y=480, z=180))
        parts.append(s3d.at(s3d.material(s3d.box(f"post_b_{sx}", 60, 60, 1130), *WOOD), x=sx, y=860, z=180))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_{sx}", 50, 420, 50), *WOOD), x=sx, y=670, z=780))
    # Sloped corrugated tin roof
    parts.append(s3d.at(s3d.material(s3d.box("tin_roof", 950, 1100, 40), *TIN), y=550, z=1360, rx=-12))
    # Real mailbox on post
    parts.append(s3d.at(s3d.material(s3d.box("mailbox_post", 60, 60, 820), *WOOD), x=340, y=670, z=270))
    parts.append(s3d.at(s3d.material(s3d.box("mailbox_box", 180, 320, 160), *MAILBOX), x=340, y=670, z=1090))
    asm = s3d.assembly("shenmue_harbor_porch_stair_entry", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
