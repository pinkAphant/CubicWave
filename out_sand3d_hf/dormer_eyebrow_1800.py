"""Metric 1800x1800x1150 mm faceted curved eyebrow attic dormer."""
import math
import sand3d as s3d

ROOF_DARK = ("painted_metal", "#373E45")
BIRCH = ("birch", "#F3F0E8")
GLASS = ("glass", "#9ED0EC")


def _eyebrow_arch_poly(outer_r_x, outer_r_z, inner_r_x, inner_r_z, segments=8):
    pts = []
    for i in range(segments + 1):
        ang = math.pi * i / segments
        pts.append((round(outer_r_x * math.cos(ang)), round(outer_r_z * math.sin(ang))))
    for i in range(segments, -1, -1):
        ang = math.pi * i / segments
        pts.append((round(inner_r_x * math.cos(ang)), round(inner_r_z * math.sin(ang))))
    return s3d.poly(pts)


def build():
    # Base curb slab seated at z=0 (1800 x 1800)
    base_slab = s3d.at(
        s3d.material(s3d.box("dormer_base_curb", 1800, 1800, 120), *ROOF_DARK),
        x=0,
        y=0,
        z=0,
    )

    # 8-segment arched barrel roof shell (z=120..1150)
    arch_shell = s3d.at(
        s3d.material(
            s3d.extrude("eyebrow_barrel_roof", _eyebrow_arch_poly(900, 1030, 760, 890, 8), 1780),
            *ROOF_DARK,
        ),
        x=0,
        y=890,
        z=120,
        rx=90,
    )

    # Recessed white birch lunette casing piers & sill
    sill = s3d.at(
        s3d.material(s3d.box("lunette_sill", 1480, 120, 60), *BIRCH),
        x=0,
        y=-780,
        z=120,
    )
    pier_l = s3d.at(
        s3d.material(s3d.box("lunette_pier_l", 200, 100, 640), *BIRCH),
        x=-625,
        y=-780,
        z=180,
    )
    pier_r = s3d.at(
        s3d.material(s3d.box("lunette_pier_r", 200, 100, 640), *BIRCH),
        x=625,
        y=-780,
        z=180,
    )
    header = s3d.at(
        s3d.material(s3d.box("lunette_header", 1460, 108, 140), *BIRCH),
        x=0,
        y=-780,
        z=740,
    )

    # Inward-tilting glazed hopper sash
    sash_frame_t = s3d.at(
        s3d.material(s3d.box("hopper_rail_top", 1040, 44, 48), *BIRCH),
        x=0,
        y=-780,
        z=692,
    )
    sash_frame_b = s3d.at(
        s3d.material(s3d.box("hopper_rail_bot", 1040, 44, 48), *BIRCH),
        x=0,
        y=-780,
        z=182,
    )
    sash_glass = s3d.at(
        s3d.material(s3d.box("hopper_glass", 980, 14, 462), *GLASS),
        x=0,
        y=-780,
        z=230,
    )
    hopper_sash = s3d.group("eyebrow_hopper_group", sash_frame_t, sash_frame_b, sash_glass)

    hopper_joint = s3d.joint(
        "eyebrow_hopper_hinge",
        hopper_sash,
        on=s3d.bbox(sill, "+Z"),
        kind="revolute",
        axis="X",
        range=(0, 40),
    )

    return s3d.assembly(
        "dormer_eyebrow_1800",
        base_slab,
        arch_shell,
        sill,
        pier_l,
        pier_r,
        header,
        hopper_joint,
    )
