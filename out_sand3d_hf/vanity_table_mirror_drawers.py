"""Bedroom dressing vanity table with three drawers and tilting oval mirror."""
import sand3d as s3d

BIRCH = ("birch", "#E3D7C5")
BRASS = ("brass", "#D8A84E")
GLASS = ("glass", "#D2E0E8")


def _drawer(prefix, x_pos, w, h, parent, joint_name):
    box = s3d.at(s3d.material(s3d.box(f"{prefix}_box", w - 16, 380, h - 16), *BIRCH), x=x_pos, y=10, z=740 - h + 8)
    front = s3d.at(s3d.material(s3d.box(f"{prefix}_front", w, 20, h), *BIRCH), x=x_pos, y=-212, z=740 - h)
    knob = s3d.at(s3d.material(s3d.box(f"{prefix}_knob", 28, 18, 28), *BRASS), x=x_pos, y=-230, z=740 - h // 2 - 14)
    grp = s3d.group(f"{prefix}_group", box, front, knob)
    return s3d.joint(
        joint_name,
        grp,
        on=s3d.bbox(parent, "-Y-Z"),
        kind="prismatic",
        axis="-Y",
        range=(0, 260),
    )


def build():
    parts = []
    # Four tapered birch legs (44 x 44 x 740 at z=0)
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"birch_leg_{sx}_{sy}", 44, 44, 740), *BIRCH),
                    x=sx * 518,
                    y=sy * 218,
                    z=0,
                )
            )

    # Drawer apron housing (1040 x 440 x 156 at z=580..736, stepped 4 mm below leg top)
    apron_outer = s3d.at(s3d.material(s3d.box("drawer_apron", 1040, 440, 156), *BIRCH), y=10, z=580)
    cav_l = s3d.at(s3d.box("cav_l", 220, 400, 120), x=-380, y=-20, z=600)
    cav_c = s3d.at(s3d.box("cav_c", 500, 400, 100), x=0, y=-20, z=620)
    cav_r = s3d.at(s3d.box("cav_r", 220, 400, 120), x=380, y=-20, z=600)
    apron = s3d.cut(apron_outer, cav_l, cav_c, cav_r)
    parts.append(apron)

    # Tabletop (1080 x 480 x 34 at z=736..770)
    top = s3d.at(s3d.material(s3d.box("vanity_tabletop", 1080, 480, 34), *BIRCH), z=736)
    parts.append(top)

    # Three sliding drawers
    j_l = _drawer("drawer_l", -380, 220, 120, apron, "drawer_l")
    j_c = _drawer("drawer_c", 0, 500, 100, apron, "drawer_c")
    j_r = _drawer("drawer_r", 380, 220, 120, apron, "drawer_r")

    # Twin tabletop yoke posts along +Y
    yoke_l = s3d.at(s3d.material(s3d.box("yoke_post_l", 36, 36, 340), *BIRCH), x=-256, y=190, z=770)
    yoke_r = s3d.at(s3d.material(s3d.box("yoke_post_r", 36, 36, 340), *BIRCH), x=256, y=190, z=770)
    parts.extend([yoke_l, yoke_r])

    # Framed oval mirror (460 x 36 x 540, facets(14), top at z=1360) pivoting on mirror_tilt
    with s3d.facets(14):
        m_frame = s3d.at(
            s3d.material(s3d.extrude("mirror_frame", s3d.ellipse(460, 540), 36), *BIRCH),
            y=208,
            z=1097,
            rx=90,
        )
        m_glass = s3d.at(
            s3d.material(s3d.extrude("mirror_glass", s3d.ellipse(410, 490), 14), *GLASS),
            y=182,
            z=1097,
            rx=90,
        )
    mirror_grp = s3d.group("mirror_group", m_frame, m_glass)
    hinge_mirror = s3d.joint(
        "mirror_tilt",
        mirror_grp,
        on=s3d.bbox(yoke_l, "+Z"),
        kind="revolute",
        axis="X",
        range=(-25, 25),
    )

    return s3d.assembly(
        "vanity_table_mirror_drawers",
        *parts,
        j_l,
        j_c,
        j_r,
        hinge_mirror,
    )
