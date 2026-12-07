"""Residential pull-down ceiling attic staircase in deployed posture (760x1400x3000mm)."""
import sand3d as s3d

BIRCH = ("birch", "#F3F0E8")
PINE = ("pine", "#C89C64")
STEEL = ("steel", "#4A5058")


def build():
    # Ceiling rough-opening box (760x1400x200 at z=2800..3000)
    frame_outer = s3d.box("ceiling_frame_outer", 760, 1400, 200)
    frame_cut = s3d.at(s3d.box("ceiling_frame_cut", 680, 1320, 220), x=0, y=0, z=-10)
    ceiling_frame = s3d.at(s3d.material(s3d.cut(frame_outer, frame_cut), *BIRCH), x=0, y=0, z=2800)

    # Pull-cord ring under ceiling hatch
    cord = s3d.at(s3d.material(s3d.box("pull_cord_stem", 12, 12, 80), *STEEL), x=0, y=-680, z=2720)
    ring = s3d.at(s3d.material(s3d.box("pull_cord_ring", 34, 14, 34), *STEEL), x=0, y=-680, z=2690)

    # Pivoted pine ladder assembly (11 individual slotted treads from z=0 to z=2820)
    str_bot = s3d.at(s3d.rect(36, 120), x=0, y=600, z=0)
    str_top = s3d.at(s3d.rect(36, 120), x=0, y=-600, z=2820)
    str_l = s3d.at(s3d.material(s3d.loft("pine_stringer_l", str_bot, str_top), *PINE), x=-290, y=0, z=0)
    str_r = s3d.at(s3d.material(s3d.loft("pine_stringer_r", str_bot, str_top), *PINE), x=290, y=0, z=0)

    treads = []
    for i in range(11):
        frac = (i + 0.5) / 11.0
        ty = 600 - frac * 1200
        tz = frac * 2800
        tread = s3d.at(s3d.material(s3d.box(f"pine_tread_{i+1}", 560, 110, 26), *PINE), x=0, y=ty, z=tz)
        treads.append(tread)

    # Twin steel scissor-arm braces connecting ceiling frame to stringers
    brace_l = s3d.at(s3d.material(s3d.box("scissor_brace_l", 20, 460, 20), *STEEL), x=-320, y=-480, z=2690, rx=-32)
    brace_r = s3d.at(s3d.material(s3d.box("scissor_brace_r", 20, 460, 20), *STEEL), x=320, y=-480, z=2690, rx=-32)

    ladder_grp = s3d.group("attic_ladder_group", str_l, str_r, *treads, brace_l, brace_r)
    s3d.joint(
        "attic_ladder_hinge",
        ladder_grp,
        on=s3d.bbox(ceiling_frame, "-Y-Z"),
        kind="revolute",
        axis="X",
        range=(0, 72),
    )

    return s3d.assembly("stair_attic_pulldown_1400", ceiling_frame, cord, ring, ladder_grp)
