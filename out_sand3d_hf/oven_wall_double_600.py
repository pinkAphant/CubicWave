"""600mm tall built-in double wall-oven kitchen tower cabinet with hinged doors and drawer."""
import sand3d as s3d

BIRCH = ("birch", "#EAE4D8")
BRUSHED = ("brushed_steel", "#B8C0C8")
GLASS = ("glass", "#242A30")
CHROME = ("chrome", "#D2D8E0")
PANEL_DARK = ("painted_metal", "#1E2228")

W, D, H = 600, 600, 2100


def build():
    parts = []
    # Cream birch tower outer carcass (open front -Y, z=0..2100)
    toe = s3d.at(s3d.material(s3d.box("tower_toe_kick", 580, 520, 100), *BIRCH), x=0, y=30, z=0)
    bot = s3d.at(s3d.material(s3d.box("tower_bottom_deck", 600, 600, 24), *BIRCH), x=0, y=0, z=100)
    top = s3d.at(s3d.material(s3d.box("tower_top_deck", 600, 600, 24), *BIRCH), x=0, y=0, z=2076)
    back = s3d.at(s3d.material(s3d.box("tower_back_wall", 592, 24, 1956), *BIRCH), x=0, y=288, z=122)
    side_l = s3d.at(s3d.material(s3d.box("tower_side_left", 24, 572, 1956), *BIRCH), x=-288, y=-10, z=122)
    side_r = s3d.at(s3d.material(s3d.box("tower_side_right", 24, 572, 1956), *BIRCH), x=288, y=-10, z=122)
    parts.extend([toe, bot, top, back, side_l, side_r])

    # Internal dividers: above drawer (z=540), between ovens (z=1020), above upper oven (z=1620)
    div_1 = s3d.at(s3d.material(s3d.box("shelf_above_drawer", 552, 560, 24), *BIRCH), x=0, y=0, z=540)
    div_2 = s3d.at(s3d.material(s3d.box("shelf_between_ovens", 552, 560, 24), *BRUSHED), x=0, y=0, z=1020)
    div_3 = s3d.at(s3d.material(s3d.box("shelf_above_ovens", 552, 560, 24), *BIRCH), x=0, y=0, z=1620)
    parts.extend([div_1, div_2, div_3])

    # Oven side liners & digital control panel at z=1510..1620
    for oz in (564, 1044):
        liner_l = s3d.at(s3d.material(s3d.box(f"oven_liner_l_{oz}", 28, 520, 440), *BRUSHED), x=-262, y=10, z=oz)
        liner_r = s3d.at(s3d.material(s3d.box(f"oven_liner_r_{oz}", 28, 520, 440), *BRUSHED), x=262, y=10, z=oz)
        rack = s3d.at(s3d.material(s3d.box(f"oven_wire_rack_{oz}", 504, 440, 14), *CHROME), x=0, y=20, z=oz + 180)
        parts.extend([liner_l, liner_r, rack])

    ctrl_panel = s3d.at(s3d.material(s3d.box("oven_digital_panel", 552, 32, 110), *PANEL_DARK), x=0, y=-276, z=1510)
    parts.append(ctrl_panel)

    # Lower warming/pan drawer (`drawer_bottom`, z=124..536)
    db_box = s3d.at(s3d.material(s3d.box("warming_drawer_box", 500, 520, 240), *BIRCH), x=0, y=-10, z=134)
    db_front = s3d.at(s3d.material(s3d.box("warming_drawer_front", 548, 24, 408), *BIRCH), x=0, y=-266, z=126)
    db_pull = s3d.at(s3d.material(s3d.box("warming_drawer_pull", 220, 22, 18), *CHROME), x=0, y=-284, z=440)
    db_grp = s3d.group("warming_drawer_group", db_box, db_front, db_pull)
    parts.append(s3d.joint("drawer_bottom", db_grp, on=s3d.bbox(bot, "-Y"), kind="prismatic", axis="-Y", range=(0, 380)))

    # Upper baking-sheet cupboard door (`door_top`, z=1644..2076)
    dt_panel = s3d.at(s3d.material(s3d.box("upper_cupboard_door", 548, 24, 428), *BIRCH), x=0, y=-266, z=1646)
    dt_knob = s3d.at(s3d.material(s3d.box("upper_door_knob", 20, 22, 48), *CHROME), x=230, y=-284, z=1700)
    dt_grp = s3d.group("upper_door_group", dt_panel, dt_knob)
    parts.append(s3d.joint("door_top", dt_grp, on=s3d.bbox(side_l, "-Y"), kind="revolute", axis="-Z", range=(0, 105)))

    # Twin drop-down glass-windowed oven doors (`oven_door_lower`, `oven_door_upper`)
    for jname, oz, oh in (("oven_door_lower", 564, 450), ("oven_door_upper", 1044, 450)):
        f_l = s3d.at(s3d.material(s3d.box(f"{jname}_stile_l", 70, 24, oh), *BRUSHED), x=-239, y=-266, z=oz)
        f_r = s3d.at(s3d.material(s3d.box(f"{jname}_stile_r", 70, 24, oh), *BRUSHED), x=239, y=-266, z=oz)
        f_b = s3d.at(s3d.material(s3d.box(f"{jname}_rail_b", 408, 24, 70), *BRUSHED), x=0, y=-266, z=oz)
        f_t = s3d.at(s3d.material(s3d.box(f"{jname}_rail_t", 408, 24, 70), *BRUSHED), x=0, y=-266, z=oz + oh - 70)
        gl = s3d.at(s3d.material(s3d.box(f"{jname}_glass", 408, 14, oh - 140), *GLASS), x=0, y=-266, z=oz + 70)
        hdl = s3d.at(s3d.material(s3d.box(f"{jname}_handle", 440, 26, 20), *CHROME), x=0, y=-288, z=oz + oh - 45)
        od_grp = s3d.group(f"{jname}_group", f_l, f_r, f_b, f_t, gl, hdl)
        anchor = div_1 if jname == "oven_door_lower" else div_2
        parts.append(s3d.joint(jname, od_grp, on=s3d.bbox(anchor, "-Y"), kind="revolute", axis="-X", range=(0, 90)))

    return s3d.assembly("oven_wall_double_600", *parts)
