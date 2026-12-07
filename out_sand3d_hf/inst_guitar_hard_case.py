"""Contoured hard-shell guitar flight case with velvet lining and hinged lid."""
import sand3d as s3d

LEATHER = ("leather", "#24262A")
VELVET = ("velvet", "#8E232B")
BRASS = ("brass", "#D8AB4E")

LOWER_H = 88
LID_H = 46
WALL_T = 16


def build():
    outer_pts = [
        (-540, -145),
        (-360, -210),
        (-180, -210),
        (-70, -145),
        (55, -170),
        (260, -90),
        (540, -90),
        (540, 90),
        (260, 90),
        (55, 170),
        (-70, 145),
        (-180, 210),
        (-360, 210),
        (-540, 145),
    ]
    inner_pts = [
        (-520, -125),
        (-355, -190),
        (-185, -190),
        (-70, -125),
        (55, -150),
        (255, -70),
        (520, -70),
        (520, 70),
        (255, 70),
        (55, 150),
        (-70, 125),
        (-185, 190),
        (-355, 190),
        (-520, 125),
    ]

    outer_shell = s3d.at(
        s3d.material(s3d.extrude("lower_shell", s3d.poly(outer_pts), LOWER_H), *LEATHER),
        z=0,
    )
    cavity = s3d.at(
        s3d.extrude("cavity_cut", s3d.poly(inner_pts), LOWER_H - WALL_T + 4),
        z=WALL_T,
    )
    lower_shell = s3d.cut(outer_shell, cavity)

    velvet_floor = s3d.at(
        s3d.material(s3d.extrude("velvet_lining", s3d.poly(inner_pts), 14), *VELVET),
        z=WALL_T,
    )
    neck_cradle = s3d.at(
        s3d.material(s3d.box("neck_support_cradle", 110, 130, 44), *VELVET),
        x=210,
        y=0,
        z=WALL_T + 14,
    )

    handle = s3d.at(
        s3d.material(s3d.box("carry_handle", 140, 24, 24), *LEATHER),
        x=-30,
        y=-168,
        z=34,
    )
    latches = []
    for i, lx in enumerate((-320, -20, 320)):
        ly = -208 if lx < -100 else (-160 if lx < 100 else -92)
        latch = s3d.at(
            s3d.material(s3d.box(f"brass_latch_{i}", 34, 10, 30), *BRASS),
            x=lx,
            y=ly,
            z=LOWER_H - 18,
        )
        latches.append(latch)

    upper_lid = s3d.at(
        s3d.material(s3d.extrude("upper_lid", s3d.poly(outer_pts), LID_H), *LEATHER),
        z=LOWER_H,
    )
    lid_badge = s3d.at(
        s3d.material(s3d.box("lid_badge", 90, 48, 10), *BRASS),
        x=-260,
        y=0,
        z=LOWER_H + LID_H,
    )
    lid_group = s3d.group("case_lid_group", upper_lid, lid_badge)

    hinge = s3d.joint(
        "case_lid_hinge",
        lid_group,
        on=s3d.bbox(lower_shell, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 95),
    )

    return s3d.assembly(
        "inst_guitar_hard_case",
        lower_shell,
        velvet_floor,
        neck_cradle,
        handle,
        *latches,
        hinge,
    )
