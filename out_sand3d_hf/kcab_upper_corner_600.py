"""Diagonal corner 600x600mm upper wall kitchen cabinet."""
import sand3d as s3d

BIRCH = ("birch", "#EAE4D8")
BRASS = ("brass", "#C89B42")


def _pent_poly(inset=0):
    return s3d.poly([
        (-300 + inset, 300 - inset),
        (300 - inset, 300 - inset),
        (300 - inset, -300 + inset),
        (20, -300 + inset),
        (-300 + inset, 20),
    ])


def build():
    bot_panel = s3d.at(
        s3d.material(s3d.extrude("upper_corner_bot", _pent_poly(), 22), *BIRCH),
        z=0,
    )
    top_panel = s3d.at(
        s3d.material(s3d.extrude("upper_corner_top", _pent_poly(), 22), *BIRCH),
        z=738,
    )
    back_y = s3d.at(
        s3d.material(s3d.box("corner_back_y", 584, 22, 712), *BIRCH),
        x=0,
        y=285,
        z=24,
    )
    back_x = s3d.at(
        s3d.material(s3d.box("corner_back_x", 22, 560, 712), *BIRCH),
        x=285,
        y=-12,
        z=24,
    )
    stile_l = s3d.at(
        s3d.material(s3d.box("corner_stile_l", 24, 280, 716), *BIRCH),
        x=-284,
        y=142,
        z=22,
    )
    stile_r = s3d.at(
        s3d.material(s3d.box("corner_stile_r", 280, 24, 716), *BIRCH),
        x=142,
        y=-284,
        z=22,
    )
    shelf_1 = s3d.at(
        s3d.material(s3d.extrude("interior_shelf_1", _pent_poly(24), 18), *BIRCH),
        z=255,
    )
    shelf_2 = s3d.at(
        s3d.material(s3d.extrude("interior_shelf_2", _pent_poly(24), 18), *BIRCH),
        z=500,
    )

    # Single beveled shaker door across 45-deg front
    door_panel = s3d.at(
        s3d.material(s3d.box("corner_shaker_door", 430, 24, 730), *BIRCH),
        x=-140,
        y=-140,
        z=15,
        rz=-45,
    )
    door_knob = s3d.at(
        s3d.material(s3d.box("brass_door_knob", 18, 28, 28), *BRASS),
        x=-40,
        y=-240,
        z=110,
        rz=-45,
    )
    door_group = s3d.group("door_corner_group", door_panel, door_knob)

    door_joint = s3d.joint(
        "door_corner",
        door_group,
        on=s3d.bbox(stile_l, "+X-Y"),
        kind="revolute",
        axis="-Z",
        range=(0, 100),
    )

    return s3d.assembly(
        "kcab_upper_corner_600",
        bot_panel,
        top_panel,
        back_y,
        back_x,
        stile_l,
        stile_r,
        shelf_1,
        shelf_2,
        door_joint,
    )
