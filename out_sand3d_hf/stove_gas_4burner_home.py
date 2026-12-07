"""760mm residential 4-burner gas range stove with hinged oven door and broiler drawer."""
import sand3d as s3d

ENAMEL = ("painted_metal", "#ECEEEB")
BRUSHED = ("brushed_steel", "#AEB5BC")
STEEL_DARK = ("steel", "#24272B")
GLASS = ("glass", "#23282E")
CHROME = ("chrome", "#D4DAE0")
CLOCK_LED = ("light", "#6BE5A0")

W, D, H = 760, 660, 1160


def build():
    parts = []
    # Main body walls (z=80..900, 760x660) + 4 stub feet (z=0..80)
    for idx, (fx, fy) in enumerate(((-330, -280), (330, -280), (-330, 280), (330, 280))):
        foot = s3d.at(s3d.material(s3d.box(f"stove_foot_{idx+1}", 48, 48, 80), *STEEL_DARK), x=fx, y=fy, z=0)
        parts.append(foot)

    bot = s3d.at(s3d.material(s3d.box("stove_bottom_plate", 760, 660, 24), *ENAMEL), x=0, y=0, z=80)
    back = s3d.at(s3d.material(s3d.box("stove_back_wall", 752, 28, 764), *ENAMEL), x=0, y=316, z=104)
    side_l = s3d.at(s3d.material(s3d.box("stove_side_left", 28, 632, 764), *ENAMEL), x=-366, y=-10, z=104)
    side_r = s3d.at(s3d.material(s3d.box("stove_side_right", 28, 632, 764), *ENAMEL), x=366, y=-10, z=104)
    mid_div = s3d.at(s3d.material(s3d.box("oven_floor_divider", 704, 620, 24), *ENAMEL), x=0, y=0, z=296)
    cooktop = s3d.at(s3d.material(s3d.box("cooktop_deck", 760, 660, 32), *BRUSHED), x=0, y=0, z=868)
    parts.extend([bot, back, side_l, side_r, mid_div, cooktop])

    # 2 wire racks inside oven chamber
    for rz in (440, 590):
        rack = s3d.at(s3d.material(s3d.box(f"oven_rack_{rz}", 716, 520, 14), *CHROME), x=0, y=20, z=rz)
        parts.append(rack)

    # 4 black cast-steel spider grates over burner rings at z=900..932
    with s3d.facets(8):
        for idx, (bx, by) in enumerate(((-190, -140), (190, -140), (-190, 110), (190, 110))):
            ring = s3d.at(s3d.material(s3d.cylinder(f"burner_ring_{idx+1}", 104, 16), *STEEL_DARK), x=bx, y=by, z=900)
            grate_x = s3d.at(s3d.material(s3d.box(f"grate_bar_x_{idx+1}", 220, 20, 18), *STEEL_DARK), x=bx, y=by, z=914)
            grate_y = s3d.at(s3d.material(s3d.box(f"grate_bar_y_{idx+1}", 20, 210, 18), *STEEL_DARK), x=bx, y=by, z=914)
            parts.extend([ring, grate_x, grate_y])

    # Rear control backsplash rising to z=1160 with digital clock display and 5 rotary knobs
    backsplash = s3d.at(s3d.material(s3d.box("control_backsplash", 760, 96, 260), *ENAMEL), x=0, y=282, z=900)
    clock = s3d.at(s3d.material(s3d.box("digital_clock_display", 140, 14, 46), *CLOCK_LED), x=0, y=230, z=1040)
    parts.extend([backsplash, clock])
    with s3d.facets(8):
        for k_i, kx in enumerate((-290, -180, 140, 220, 300)):
            knob = s3d.at(s3d.material(s3d.cylinder(f"burner_knob_{k_i+1}", 38, 22), *STEEL_DARK), x=kx, y=234, z=1020, rx=90)
            parts.append(knob)

    # Windowed oven door (`oven_door`) swinging down via `axis='-X'`
    f_l = s3d.at(s3d.material(s3d.box("oven_door_stile_l", 76, 24, 536), *ENAMEL), x=-338, y=-292, z=324)
    f_r = s3d.at(s3d.material(s3d.box("oven_door_stile_r", 76, 24, 536), *ENAMEL), x=338, y=-292, z=324)
    f_b = s3d.at(s3d.material(s3d.box("oven_door_rail_b", 600, 24, 76), *ENAMEL), x=0, y=-292, z=324)
    f_t = s3d.at(s3d.material(s3d.box("oven_door_rail_t", 600, 24, 86), *ENAMEL), x=0, y=-292, z=774)
    gl = s3d.at(s3d.material(s3d.box("oven_door_glass", 600, 14, 374), *GLASS), x=0, y=-292, z=400)
    hdl = s3d.at(s3d.material(s3d.box("oven_towel_bar_handle", 640, 28, 22), *CHROME), x=0, y=-316, z=816)
    door_grp = s3d.group("oven_door_group", f_l, f_r, f_b, f_t, gl, hdl)
    parts.append(s3d.joint("oven_door", door_grp, on=s3d.bbox(mid_div, "-Y"), kind="revolute", axis="-X", range=(0, 90)))

    # Lower storage/broiler drawer (`broiler_drawer`, z=104..292)
    dr_box = s3d.at(s3d.material(s3d.box("broiler_drawer_bin", 660, 560, 130), *BRUSHED), x=0, y=-10, z=110)
    dr_front = s3d.at(s3d.material(s3d.box("broiler_drawer_front", 752, 24, 186), *ENAMEL), x=0, y=-292, z=106)
    dr_pull = s3d.at(s3d.material(s3d.box("broiler_drawer_pull", 260, 18, 16), *CHROME), x=0, y=-312, z=252)
    dr_grp = s3d.group("broiler_drawer_group", dr_box, dr_front, dr_pull)
    parts.append(s3d.joint("broiler_drawer", dr_grp, on=s3d.bbox(bot, "-Y"), kind="prismatic", axis="-Y", range=(0, 380)))

    return s3d.assembly("stove_gas_4burner_home", *parts)
