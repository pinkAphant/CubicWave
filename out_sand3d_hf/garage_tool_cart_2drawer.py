"""Compact matte-black mechanic rolling service tool cart with 2 drawers and flip-up lid."""
import sand3d as s3d

CHARCOAL = ("painted_metal", "#262A30")
CHROME = ("chrome", "#D2D8E0")
RUBBER = ("rubber", "#1B1D20")
RED_CAN = ("plastic", "#C82E28")

W, D, H = 780, 460, 960


def build():
    parts = []
    # 4 casters at z=0..100
    with s3d.facets(8):
        for idx, (cx, cy) in enumerate(((-330, -185), (330, -185), (-330, 185), (330, 185))):
            fork = s3d.at(s3d.material(s3d.box(f"caster_fork_{idx+1}", 42, 42, 44), *CHARCOAL), x=cx, y=cy, z=60)
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"caster_wheel_{idx+1}", 84, 30), *RUBBER),
                x=cx - 15, y=cy, z=42, ry=90,
            )
            parts.extend([fork, wheel])

    # 4-post angle frame (z=100..920)
    for idx, (px, py) in enumerate(((-350, -210), (350, -210), (-350, 210), (350, 210))):
        post = s3d.at(s3d.material(s3d.box(f"frame_post_{idx+1}", 36, 36, 820), *CHARCOAL), x=px, y=py, z=100)
        parts.append(post)

    # Lower deep open parts shelf (z=140..220)
    low_bot = s3d.at(s3d.material(s3d.box("lower_shelf_floor", 736, 456, 22), *CHARCOAL), x=0, y=0, z=140)
    low_f = s3d.at(s3d.material(s3d.box("lower_shelf_rim_f", 728, 16, 62), *CHARCOAL), x=0, y=-220, z=160)
    low_b = s3d.at(s3d.material(s3d.box("lower_shelf_rim_b", 728, 16, 62), *CHARCOAL), x=0, y=220, z=160)
    low_l = s3d.at(s3d.material(s3d.box("lower_shelf_rim_l", 16, 424, 62), *CHARCOAL), x=-360, y=0, z=160)
    low_r = s3d.at(s3d.material(s3d.box("lower_shelf_rim_r", 16, 424, 62), *CHARCOAL), x=360, y=0, z=160)
    parts.extend([low_bot, low_f, low_b, low_l, low_r])

    # Side chrome push bar (-X) & spray-can caddy (+X) within 780 mm total width
    with s3d.facets(8):
        push_l = s3d.at(s3d.material(s3d.box("push_bar_arm_f", 36, 20, 20), *CHROME), x=-370, y=-170, z=840)
        push_r = s3d.at(s3d.material(s3d.box("push_bar_arm_b", 36, 20, 20), *CHROME), x=-370, y=170, z=840)
        push_bar = s3d.at(s3d.material(s3d.cylinder("chrome_push_bar", 22, 380), *CHROME), x=-379, y=190, z=850, rx=90)
        parts.extend([push_l, push_r, push_bar])

    caddy = s3d.at(s3d.material(s3d.box("spray_can_caddy", 52, 340, 56), *CHARCOAL), x=364, y=0, z=760)
    parts.append(caddy)
    with s3d.facets(6):
        for c_i, cy in enumerate((-90, 0, 90)):
            can = s3d.at(s3d.material(s3d.cylinder(f"spray_can_{c_i+1}", 38, 140), *RED_CAN), x=370, y=cy, z=780)
            parts.append(can)

    # Upper hollowed drawer chest + top tool tray (z=540..920, side panels inset 4 mm from posts)
    chest_bot = s3d.at(s3d.material(s3d.box("chest_bottom_plate", 736, 456, 22), *CHARCOAL), x=0, y=0, z=540)
    chest_mid = s3d.at(s3d.material(s3d.box("chest_tray_floor", 720, 440, 22), *CHARCOAL), x=0, y=0, z=830)
    chest_back = s3d.at(s3d.material(s3d.box("chest_back_wall", 720, 22, 360), *CHARCOAL), x=0, y=217, z=562)
    chest_l = s3d.at(s3d.material(s3d.box("chest_side_left", 22, 434, 360), *CHARCOAL), x=-353, y=-10, z=562)
    chest_r = s3d.at(s3d.material(s3d.box("chest_side_right", 22, 434, 360), *CHARCOAL), x=353, y=-10, z=562)
    tray_f = s3d.at(s3d.material(s3d.box("top_tray_front_lip", 684, 22, 74), *CHARCOAL), x=0, y=-217, z=848)
    parts.extend([chest_bot, chest_mid, chest_back, chest_l, chest_r, tray_f])

    # 2 real sliding drawers (`cart_drawer_1`, `cart_drawer_2`)
    for jname, dz in (("cart_drawer_1", 564), ("cart_drawer_2", 698)):
        db = s3d.at(s3d.material(s3d.box(f"{jname}_bin", 640, 400, 96), *CHARCOAL), x=0, y=-10, z=dz + 8)
        df = s3d.at(s3d.material(s3d.box(f"{jname}_front", 680, 22, 128), *CHARCOAL), x=0, y=-204, z=dz)
        dp = s3d.at(s3d.material(s3d.box(f"{jname}_pull", 420, 16, 16), *CHROME), x=0, y=-220, z=dz + 88)
        d_grp = s3d.group(f"{jname}_group", db, df, dp)
        parts.append(s3d.joint(jname, d_grp, on=s3d.bbox(chest_bot, "-Y"), kind="prismatic", axis="-Y", range=(0, 320)))

    # Flip-up lid (`cart_top_lid`) at z=922..960
    lid_plate = s3d.at(s3d.material(s3d.box("cart_flip_lid", 740, 460, 38), *CHARCOAL), x=0, y=0, z=922)
    lid_handle = s3d.at(s3d.material(s3d.box("lid_chrome_handle", 360, 18, 18), *CHROME), x=0, y=-222, z=932)
    lid_grp = s3d.group("cart_top_lid_group", lid_plate, lid_handle)
    parts.append(s3d.joint("cart_top_lid", lid_grp, on=s3d.bbox(chest_back, "+Y+Z"), kind="revolute", axis="X", range=(0, 95)))

    return s3d.assembly("garage_tool_cart_2drawer", *parts)
