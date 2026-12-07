"""Tiered birch desktop stationery organizer with sliding mini drawer and sticky-note cube."""
import sand3d as s3d

BIRCH = ("birch", "#D5B17E")
BRASS = ("brass", "#D8AB4E")
YELLOW = ("plastic", "#F7DC5B")


def build():
    base_floor = s3d.at(s3d.material(s3d.box("caddy_base_floor", 260, 160, 12), *BIRCH), z=0)
    back_wall = s3d.at(s3d.material(s3d.box("caddy_back_wall", 260, 12, 132), *BIRCH), y=74, z=12)
    wall_l = s3d.at(s3d.material(s3d.box("caddy_left_wall", 12, 148, 132), *BIRCH), x=-124, y=-6, z=12)
    wall_r = s3d.at(s3d.material(s3d.box("caddy_right_wall", 12, 148, 132), *BIRCH), x=124, y=-6, z=12)
    rear_divider = s3d.at(s3d.material(s3d.box("rear_slot_divider", 236, 12, 108), *BIRCH), y=24, z=12)
    mid_shelf = s3d.at(s3d.material(s3d.box("mid_shelf_deck", 236, 98, 12), *BIRCH), y=-31, z=48)
    cubby_mid = s3d.at(s3d.material(s3d.box("pen_cubby_divider", 12, 52, 56), *BIRCH), x=0, y=-2, z=60)
    cubby_front = s3d.at(s3d.material(s3d.box("pen_cubby_front", 236, 12, 32), *BIRCH), y=-28, z=60)
    sticky_notes = s3d.at(
        s3d.material(s3d.box("sticky_note_cube", 82, 44, 34), *YELLOW),
        x=48, y=-54, z=60,
    )
    bay_pier = s3d.at(s3d.material(s3d.box("lower_bay_pier", 14, 98, 36), *BIRCH), x=4, y=-31, z=12)

    drawer_box = s3d.at(s3d.material(s3d.box("mini_drawer_box", 112, 92, 32), *BIRCH), x=-60, y=-26, z=14)
    drawer_knob = s3d.at(s3d.material(s3d.box("drawer_brass_knob", 24, 12, 12), *BRASS), x=-60, y=-74, z=24)
    drawer_group = s3d.group("drawer_group", drawer_box, drawer_knob)

    s3d.joint(
        "drawer_slide",
        drawer_group,
        on=s3d.bbox(base_floor, "-Y+Z"),
        kind="prismatic",
        axis="Y",
        range=(-110, 0),
    )

    return s3d.assembly(
        "desk_organizer_caddy",
        base_floor, back_wall, wall_l, wall_r,
        rear_divider, mid_shelf, cubby_mid, cubby_front,
        sticky_notes, bay_pier, drawer_group,
    )
