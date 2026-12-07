"""900mm heavy-duty residential 6-burner brushed_steel gas range with hinged oven door."""
import sand3d as s3d

BRUSHED = ("brushed_steel", "#B2BAC0")
STEEL_DARK = ("steel", "#23262A")
KNOB_RED = ("glossy_plastic", "#B8352D")
GLASS = ("glass", "#23282E")
CHROME = ("chrome", "#D4DAE0")

W, D, H = 900, 680, 960


def build():
    parts = []
    # Four chunky adjustable steel legs (z=0..100)
    with s3d.facets(8):
        for idx, (lx, ly) in enumerate(((-390, -280), (390, -280), (-390, 280), (390, 280))):
            leg = s3d.at(s3d.material(s3d.cylinder(f"range_steel_leg_{idx+1}", 54, 104), *STEEL_DARK), x=lx, y=fy if False else ly, z=0)
            parts.append(leg)

    # Brushed_steel body carcass (z=100..900, 900x680)
    bot = s3d.at(s3d.material(s3d.box("range_bottom_deck", 900, 680, 28), *BRUSHED), x=0, y=0, z=100)
    back = s3d.at(s3d.material(s3d.box("range_back_wall", 892, 32, 748), *BRUSHED), x=0, y=324, z=128)
    side_l = s3d.at(s3d.material(s3d.box("range_side_left", 32, 648, 748), *BRUSHED), x=-434, y=-10, z=128)
    side_r = s3d.at(s3d.material(s3d.box("range_side_right", 32, 648, 748), *BRUSHED), x=434, y=-10, z=128)
    apron = s3d.at(s3d.material(s3d.box("front_control_apron", 836, 160, 140), *BRUSHED), x=0, y=-240, z=736)
    cooktop = s3d.at(s3d.material(s3d.box("range_cooktop_deck", 900, 680, 32), *BRUSHED), x=0, y=0, z=876)
    riser = s3d.at(s3d.material(s3d.box("rear_island_trim", 892, 48, 52), *BRUSHED), x=0, y=316, z=908)
    parts.extend([bot, back, side_l, side_r, apron, cooktop, riser])

    # 2 wire racks inside wide baking chamber
    for rz in (300, 480):
        rack = s3d.at(s3d.material(s3d.box(f"baking_rack_{rz}", 848, 560, 14), *CHROME), x=0, y=20, z=rz)
        parts.append(rack)

    # 6 heavy cast-steel burner grates on top (z=908..940)
    with s3d.facets(8):
        for bx in (-280, 0, 280):
            for by in (-150, 120):
                ring = s3d.at(s3d.material(s3d.cylinder(f"burner_{bx}_{by}", 108, 16), *STEEL_DARK), x=bx, y=by, z=908)
                gx = s3d.at(s3d.material(s3d.box(f"grate_x_{bx}_{by}", 230, 20, 20), *STEEL_DARK), x=bx, y=by, z=920)
                gy = s3d.at(s3d.material(s3d.box(f"grate_y_{bx}_{by}", 20, 220, 20), *STEEL_DARK), x=bx, y=by, z=920)
                parts.extend([ring, gx, gy])

        # 7 oversized crimson-accented knobs on front control apron
        for k_i in range(7):
            kx = -330 + k_i * 110
            knob = s3d.at(s3d.material(s3d.cylinder(f"pro_burner_knob_{k_i+1}", 44, 24), *KNOB_RED), x=kx, y=-308, z=806, rx=90)
            parts.append(knob)

    # Heavy tubular-handled windowed oven door (`oven_door`) hinging downward
    f_l = s3d.at(s3d.material(s3d.box("oven_door_stile_l", 84, 26, 592), *BRUSHED), x=-392, y=-298, z=132)
    f_r = s3d.at(s3d.material(s3d.box("oven_door_stile_r", 84, 26, 592), *BRUSHED), x=392, y=-298, z=132)
    f_b = s3d.at(s3d.material(s3d.box("oven_door_rail_b", 700, 26, 84), *BRUSHED), x=0, y=-298, z=132)
    f_t = s3d.at(s3d.material(s3d.box("oven_door_rail_t", 700, 26, 94), *BRUSHED), x=0, y=-298, z=630)
    gl = s3d.at(s3d.material(s3d.box("oven_door_window", 700, 14, 414), *GLASS), x=0, y=-298, z=216)
    hdl = s3d.at(s3d.material(s3d.box("oven_tubular_handle", 760, 32, 24), *CHROME), x=0, y=-324, z=676)
    door_grp = s3d.group("pro_oven_door_group", f_l, f_r, f_b, f_t, gl, hdl)
    parts.append(s3d.joint("oven_door", door_grp, on=s3d.bbox(bot, "-Y"), kind="revolute", axis="-X", range=(0, 90)))

    return s3d.assembly("stove_pro_6burner_900", *parts)
