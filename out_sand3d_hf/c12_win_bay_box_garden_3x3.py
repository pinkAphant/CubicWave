"""C12 3000x680x3000 mm contemporary kitchen garden-box window wall with sliding vents."""
import sand3d as s3d

SAGE_PINE = ("pine", "#95A193")
ALUM = ("aluminium", "#343940")
GLASS = ("glass", "#A8D8F0")
BIRCH = ("birch", "#F2EFE8")

W, D, H = 3000, 680, 3000


def build():
    parts = []
    # Sage pine wall framing 1500x1100 mm opening at z=1050..2150 mm (y=110..340 -> back at +340)
    wall_bot = s3d.at(s3d.material(s3d.box("wall_below_window", 3000, 220, 1050), *SAGE_PINE), x=0, y=230, z=0)
    wall_l = s3d.at(s3d.material(s3d.box("wall_pier_left", 750, 220, 1100), *SAGE_PINE), x=-1125, y=230, z=1050)
    wall_r = s3d.at(s3d.material(s3d.box("wall_pier_right", 750, 220, 1100), *SAGE_PINE), x=1125, y=230, z=1050)
    wall_top = s3d.at(s3d.material(s3d.box("wall_above_window", 3000, 220, 850), *SAGE_PINE), x=0, y=230, z=2150)
    parts.extend([wall_bot, wall_l, wall_r, wall_top])

    # Projecting 460 mm outward greenhouse box in dark aluminium framing (y=-340..+120)
    box_floor = s3d.at(s3d.material(s3d.box("garden_box_floor", 1500, 460, 42), *ALUM), x=0, y=-110, z=1050)
    box_post_l = s3d.at(s3d.material(s3d.box("garden_box_post_l", 42, 42, 838), *ALUM), x=-729, y=-319, z=1092)
    box_post_r = s3d.at(s3d.material(s3d.box("garden_box_post_r", 42, 42, 838), *ALUM), x=729, y=-319, z=1092)
    box_head = s3d.at(s3d.material(s3d.box("garden_box_header", 1500, 42, 42), *ALUM), x=0, y=-319, z=1930)
    front_glass = s3d.at(s3d.material(s3d.box("front_display_glass", 1416, 16, 838), *GLASS), x=0, y=-319, z=1092)
    roof_glass = s3d.at(
        s3d.material(s3d.box("sloped_roof_glass", 1480, 480, 18), *GLASS),
        x=0, y=-110, z=2030, rx=22,
    )
    parts.extend([box_floor, box_post_l, box_post_r, box_head, front_glass, roof_glass])

    # Two interior birch herb shelves spanning into front/back posts
    for s_i, sz in enumerate((1320, 1640)):
        shelf = s3d.at(s3d.material(s3d.box(f"herb_shelf_{s_i+1}", 1440, 420, 24), *BIRCH), x=0, y=-110, z=sz)
        parts.append(shelf)

    # Twin vertically sliding glazed side vents (`garden_vent_l_slide`, `garden_vent_r_slide`)
    for side, vx, jname in (("left", -729, "garden_vent_l_slide"), ("right", 729, "garden_vent_r_slide")):
        vent_bot = s3d.at(s3d.material(s3d.box(f"vent_rail_bot_{side}", 32, 360, 36), *ALUM), x=vx, y=-110, z=1094)
        vent_top = s3d.at(s3d.material(s3d.box(f"vent_rail_top_{side}", 32, 360, 36), *ALUM), x=vx, y=-110, z=1478)
        vent_glass = s3d.at(s3d.material(s3d.box(f"vent_glass_{side}", 16, 320, 348), *GLASS), x=vx, y=-110, z=1130)
        vent_grp = s3d.group(f"garden_vent_{side}_group", vent_bot, vent_top, vent_glass)
        anchor_solid = box_post_l if side == "left" else box_post_r
        vent_joint = s3d.joint(
            jname,
            vent_grp,
            on=s3d.bbox(anchor_solid, "+Y"),
            kind="prismatic",
            axis="Z",
            range=(0, 420),
        )
        parts.append(vent_joint)

    return s3d.assembly("c12_win_bay_box_garden_3x3", *parts)
