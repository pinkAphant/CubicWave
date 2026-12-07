"""C12 3000x2200x1750 mm contemporary shed-roof attic dormer with twin sliding sashes."""
import sand3d as s3d

SAGE_PINE = ("pine", "#95A193")
ROOF_METAL = ("painted_metal", "#373E45")
BIRCH = ("birch", "#F2EFE8")
GLASS = ("glass", "#9ED0EC")

W, D, H = 3000, 2200, 1750


def build():
    parts = []
    # Base sill plate (z=0..80) + sage pine cheek walls
    sill = s3d.at(s3d.material(s3d.box("dormer_base_sill", 3000, 2200, 80), *SAGE_PINE), x=0, y=0, z=0)
    cheek_l = s3d.at(s3d.material(s3d.box("dormer_cheek_left", 160, 2192, 1340), *SAGE_PINE), x=-1420, y=0, z=80)
    cheek_r = s3d.at(s3d.material(s3d.box("dormer_cheek_right", 160, 2192, 1340), *SAGE_PINE), x=1420, y=0, z=80)
    back_w = s3d.at(s3d.material(s3d.box("dormer_rear_wall", 2680, 140, 1080), *SAGE_PINE), x=0, y=1026, z=80)
    parts.extend([sill, cheek_l, cheek_r, back_w])

    # Front wall framing twin side-by-side 960x1050 mm clear window openings (y=-1020)
    f_knee = s3d.at(s3d.material(s3d.box("front_knee_wall", 2680, 160, 260), *SAGE_PINE), x=0, y=-1020, z=80)
    f_pier_l = s3d.at(s3d.material(s3d.box("front_pier_left", 240, 160, 1050), *SAGE_PINE), x=-1220, y=-1020, z=340)
    f_mullion = s3d.at(s3d.material(s3d.box("front_center_mullion", 280, 160, 1050), *SAGE_PINE), x=0, y=-1020, z=340)
    f_pier_r = s3d.at(s3d.material(s3d.box("front_pier_right", 240, 160, 1050), *SAGE_PINE), x=1220, y=-1020, z=340)
    f_head = s3d.at(s3d.material(s3d.box("front_header_wall", 2680, 160, 240), *SAGE_PINE), x=0, y=-1020, z=1390)
    parts.extend([f_knee, f_pier_l, f_mullion, f_pier_r, f_head])

    # Upper fixed panes + sliding lower glazed sashes
    for side, wx, jname in (("left", -620, "dormer_win_l_slide"), ("right", 620, "dormer_win_r_slide")):
        up_glass = s3d.at(s3d.material(s3d.box(f"upper_glass_{side}", 940, 20, 520), *GLASS), x=wx, y=-1010, z=860)
        parts.append(up_glass)

        sash_frame_b = s3d.at(s3d.material(s3d.box(f"sash_bot_{side}", 940, 32, 48), *BIRCH), x=wx, y=-1034, z=344)
        sash_frame_t = s3d.at(s3d.material(s3d.box(f"sash_top_{side}", 940, 32, 48), *BIRCH), x=wx, y=-1034, z=820)
        sash_glass = s3d.at(s3d.material(s3d.box(f"sash_glass_{side}", 900, 16, 430), *GLASS), x=wx, y=-1034, z=392)
        sash_grp = s3d.group(f"dormer_sash_{side}_group", sash_frame_b, sash_frame_t, sash_glass)

        sash_joint = s3d.joint(
            jname,
            sash_grp,
            on=s3d.bbox(f_mullion, "-Y"),
            kind="prismatic",
            axis="Z",
            range=(0, 440),
        )
        parts.append(sash_joint)

    # Low-slope 2:12 charcoal painted_metal roof cap with white birch fascia (z=1160..1750)
    roof_cap = s3d.at(
        s3d.material(s3d.box("shed_roof_cap", 2990, 2160, 110), *ROOF_METAL),
        x=0, y=0, z=1460, rx=9.5,
    )
    fascia = s3d.at(s3d.material(s3d.box("front_birch_fascia", 2980, 42, 160), *BIRCH), x=0, y=-1070, z=1590)
    parts.extend([roof_cap, fascia])

    return s3d.assembly("c12_dormer_shed_double_3000", *parts)
