"""Aged pine and mossy stone covered front porch stair entry."""
import sand3d as s3d

PINE = ("pine", "#7C5836")
MOSS = ("rock", "#5C6B57")
IRON = ("steel", "#363A40")
BOX_RED = ("painted_metal", "#9E322B")


def build():
    parts = []
    # Two timber steps at z=0..180 and z=180..360
    parts.append(s3d.at(s3d.material(s3d.box("step_lower", 900, 280, 180), *PINE), y=-420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("step_upper", 900, 280, 180), *PINE), y=-140, z=180))
    # Mossy stone porch deck at z=360..420
    parts.append(s3d.at(s3d.material(s3d.box("porch_deck", 950, 520, 60), *MOSS), y=140, z=360))
    # Handrails on both sides
    for side, sx in [("left", -420), ("right", 420)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_post_a_{side}", 44, 44, 720), *PINE), x=sx, y=-420, z=180))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_post_b_{side}", 44, 44, 720), *PINE), x=sx, y=-140, z=360))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_top_{side}", 44, 380, 40), *PINE), x=sx, y=-280, z=820))
    # Canopy posts and roof
    parts.append(s3d.at(s3d.material(s3d.box("canopy_post_-480", 60, 60, 1020), *PINE), x=-420, y=340, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_post_480", 60, 60, 1020), *PINE), x=420, y=340, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_roof", 1000, 620, 60), *MOSS), y=120, z=1400))
    # Real mailbox on post at z=420..950
    parts.append(s3d.at(s3d.material(s3d.box("mailbox_post", 60, 60, 440), *PINE), x=320, y=-420, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("mailbox_box", 180, 320, 140), *BOX_RED), x=320, y=-420, z=810))
    return s3d.assembly("shenmue_sakura_porch_stair_entry", *parts)
