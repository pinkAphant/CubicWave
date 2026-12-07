"""Tall walnut and crimson rambutan apothecary cabinet with sliding prismatic drawer and hinged lower door."""
import sand3d as s3d

WALNUT = ("walnut", "#5B3821")
CRIMSON = ("painted_metal", "#B41E3A")
BRASS = ("brass", "#D6AA44")

W, D, H = 680, 420, 1360
WALL_T = 24
LEG_H = 120


def build():
    parts = []
    # Four sturdy corner legs at z=0
    for i, (lx, ly) in enumerate([(-290, -160), (290, -160), (-290, 160), (290, 160)]):
        parts.append(
            s3d.at(s3d.material(s3d.box(f"cabinet_leg_{i}", 48, 48, LEG_H), *WALNUT), x=lx, y=ly, z=0)
        )

    # Lower enclosed carcass (from z=120 to z=760) with carved front cavity
    lower_raw = s3d.at(s3d.box("lower_carcass", W, D, 640), z=LEG_H)
    lower_carcass = s3d.material(s3d.shell(lower_raw, WALL_T, open="-Y"), *WALNUT)
    parts.append(lower_carcass)

    # Upper open apothecary bay (from z=760 to z=1300)
    upper_raw = s3d.at(s3d.box("upper_carcass", W, D, 540), z=LEG_H + 640)
    upper_carcass = s3d.material(s3d.shell(upper_raw, WALL_T, open="-Y"), *WALNUT)
    parts.append(upper_carcass)

    # Interior shelf inside upper bay (8mm inset from back wall)
    shelf = s3d.at(
        s3d.material(s3d.box("upper_shelf", W - 2 * WALL_T, D - WALL_T - 12, 22), *WALNUT),
        x=0,
        y=WALL_T // 2 - 6,
        z=LEG_H + 640 + 260,
    )
    parts.append(shelf)

    # Prismatic sliding drawer inside upper bay lower half
    drawer_box_raw = s3d.at(
        s3d.box("apothecary_drawer_box", W - 2 * WALL_T - 12, D - WALL_T - 20, 210),
        x=0,
        y=10,
        z=LEG_H + 640 + 24,
    )
    drawer_box = s3d.material(s3d.shell(drawer_box_raw, 18, open="+Z"), *CRIMSON)
    drawer_pull = s3d.at(
        s3d.material(s3d.box("drawer_pull", 110, 22, 26), *BRASS),
        x=0,
        y=-(D - WALL_T - 20) // 2 - 1,
        z=LEG_H + 640 + 115,
    )
    drawer_grp = s3d.group("apothecary_drawer_group", drawer_box, drawer_pull)
    s3d.joint(
        "drawer_slide",
        drawer_grp,
        on=s3d.bbox(upper_carcass, "-Y-Z"),
        kind="prismatic",
        axis="-Y",
        range=(0, 280),
    )
    parts.append(drawer_grp)

    # Hinged lower cabinet door (proud on -Y front face)
    door_panel = s3d.at(
        s3d.material(s3d.box("lower_door_panel", W - 2 * WALL_T - 12, 24, 640 - 2 * WALL_T - 12), *CRIMSON),
        x=0,
        y=-(D // 2) - 12,
        z=LEG_H + WALL_T + 6,
    )
    door_knob = s3d.at(
        s3d.material(s3d.box("door_knob", 24, 24, 64), *BRASS),
        x=W // 2 - 80,
        y=-(D // 2) - 36,
        z=LEG_H + 300,
    )
    door_grp = s3d.group("lower_door_group", door_panel, door_knob)
    s3d.joint(
        "lower_door_hinge",
        door_grp,
        on=s3d.bbox(lower_carcass, "-X-Y"),
        kind="revolute",
        axis="-Z",
        range=(0, 105),
    )
    parts.append(door_grp)

    # Crown cornice & spiky rambutan crest on top
    cornice = s3d.at(s3d.material(s3d.box("crown_cornice", W + 32, D + 24, 36), *CRIMSON), z=LEG_H + 1180)
    parts.append(cornice)
    with s3d.facets(8):
        for idx, cx in enumerate([-240, -120, 0, 120, 240]):
            parts.append(
                s3d.at(
                    s3d.material(s3d.cone(f"crown_spike_{idx}", 36, 64, d2=12), *BRASS),
                    x=cx,
                    y=0,
                    z=LEG_H + 1216,
                )
            )

    return s3d.assembly("rmb_rambutan_apothecary_cabinet", *parts)
