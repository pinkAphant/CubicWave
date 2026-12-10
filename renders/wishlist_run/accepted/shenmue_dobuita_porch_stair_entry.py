"""Weathered cedar and slate covered front porch with two timber steps, handrail, and mailbox."""
import sand3d as s3d

CEDAR = ("walnut", "#6E472B")
SLATE = ("rock", "#3B424C")
PINE = ("pine", "#C89F6E")
BRASS = ("brass", "#D8A84E")
IRON = ("steel", "#2E3238")


def build():
    parts = []
    # Two timber steps at z=0..160 and z=160..320
    parts.append(s3d.material(s3d.box("porch_step_lower", 950, 280, 160), *CEDAR))
    parts.append(s3d.at(s3d.material(s3d.box("porch_step_upper", 950, 280, 160), *CEDAR), y=280, z=160))
    # Main porch deck at z=320..420
    parts.append(s3d.at(s3d.material(s3d.box("porch_deck", 950, 540, 100), *CEDAR), y=690, z=320))
    # Slate tile threshold at front
    parts.append(s3d.at(s3d.material(s3d.box("slate_threshold", 950, 220, 20), *SLATE), y=690, z=420))
    # Side handrails
    for side, sx in [("left", -445), ("right", 445)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"handrail_post_f_{side}", 44, 44, 760), *CEDAR), x=sx, y=180, z=160))
        parts.append(s3d.at(s3d.material(s3d.box(f"handrail_post_b_{side}", 44, 44, 760), *CEDAR), x=sx, y=920, z=420))
        parts.append(s3d.at(s3d.material(s3d.box(f"handrail_beam_{side}", 44, 780, 44), *CEDAR), x=sx, y=550, z=880, rx=20))
    # Canopy roof posts and slate roof
    parts.append(s3d.at(s3d.material(s3d.box("canopy_post_l", 60, 60, 1280), *CEDAR), x=-430, y=900, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_post_r", 60, 60, 1280), *CEDAR), x=430, y=900, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_roof", 950, 1100, 60), *SLATE), y=550, z=1340))
    # Real mailbox on post
    parts.append(s3d.at(s3d.material(s3d.box("mailbox_post", 56, 56, 820), *PINE), x=340, y=220, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("mailbox_box", 140, 260, 120), *IRON), x=340, y=220, z=1240))
    parts.append(s3d.at(s3d.material(s3d.box("mailbox_flag", 16, 24, 80), *BRASS), x=416, y=180, z=1300))
    return s3d.assembly("shenmue_dobuita_porch_stair_entry", *parts)
