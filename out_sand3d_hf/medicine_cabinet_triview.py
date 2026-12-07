"""Tri-view three-door mirrored bathroom medicine cabinet."""
import sand3d as s3d

CAB_WHITE = ("painted_metal", "#EEF0F1")
MIRROR = ("glass", "#D6E4EC")

WIDTH = 1080
DEPTH = 160
HEIGHT = 740


def build():
    parts = []
    # Three-bay painted_metal cabinet box (1080 x 136 x 740 at y=+12 -> y=-56..+80)
    cab_outer = s3d.at(
        s3d.material(s3d.box("med_cabinet_box", WIDTH, DEPTH - 24, HEIGHT), *CAB_WHITE),
        y=12,
        z=0,
    )
    cutters = []
    for bx in (-348, 0, 348):
        bay_cut = s3d.at(
            s3d.box(f"med_bay_cut_{bx}", 336, 116, 700),
            x=bx,
            y=-4,
            z=20,
        )
        cutters.append(bay_cut)
    cab_box = s3d.cut(cab_outer, *cutters)
    parts.append(cab_box)

    # Two interior shelves across the 3 bays
    for sz in (240, 480):
        for bx in (-348, 0, 348):
            shelf = s3d.at(
                s3d.material(s3d.box(f"med_shelf_{bx}_{sz}", 338, 110, 14), *CAB_WHITE),
                x=bx,
                y=4,
                z=sz,
            )
            parts.append(shelf)

    # Three hinged beveled mirror doors (356 x 24 x 740) at y=-68 (y=-80..-56)
    doors = [
        ("left", -358, "mirror_door_l", "-X-Y", "Z"),
        ("center", 0, "mirror_door_c", "-X-Y", "-Z"),
        ("right", 358, "mirror_door_r", "+X-Y", "-Z"),
    ]
    for dname, dx, jname, janchor, jaxis in doors:
        backing = s3d.at(
            s3d.material(s3d.box(f"med_door_back_{dname}", 356, 14, HEIGHT), *CAB_WHITE),
            x=dx,
            y=-63,
            z=0,
        )
        glass = s3d.at(
            s3d.material(s3d.box(f"med_door_mirror_{dname}", 348, 12, HEIGHT - 8), *MIRROR),
            x=dx,
            y=-74,
            z=4,
        )
        door_grp = s3d.group(f"med_door_group_{dname}", backing, glass)
        joint = s3d.joint(
            jname,
            door_grp,
            on=s3d.bbox(cab_box, janchor),
            kind="revolute",
            axis=jaxis,
            range=(0, 100),
        )
        parts.append(joint)

    return s3d.assembly("medicine_cabinet_triview", *parts)
