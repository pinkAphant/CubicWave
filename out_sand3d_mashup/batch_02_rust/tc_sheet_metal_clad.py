"""Sheet-metal clad tool cupboard with riveted doors and red codelock 920x600x1740 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#4C5A63")
STEEL = ("steel", "#586068")
RUST = ("painted_metal", "#8C4A2F")
LED = ("light", "#FF3B30")
KEYPAD = ("plastic", "#23262A")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth_base", 920, 600, 60), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_floor", 920, 600, 36), *BODY), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_back", 920, 36, 1540), *BODY), y=282, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_l", 36, 600, 1540), *BODY), x=-442, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_r", 36, 600, 1540), *BODY), x=442, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_top", 940, 620, 40), *BODY), z=1600))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_1", 848, 540, 28), *BODY), y=10, z=599))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_2", 848, 540, 28), *BODY), y=10, z=1107))
    parts.append(s3d.at(s3d.material(s3d.box("door_left", 416, 30, 1447), *BODY), x=-214, y=-285, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("door_right", 416, 30, 1447), *BODY), x=214, y=-285, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 20, 36, 130), *STEEL), x=-38, y=-314, z=754))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 20, 36, 130), *STEEL), x=38, y=-314, z=754))
    for sx in (-464, 464):
        for sz in (100, 1510):
            parts.append(s3d.at(s3d.material(s3d.box(f"brace_{sx}_{sz}", 22, 90, 80), *STEEL), x=sx, y=-255, z=sz))
    parts.append(s3d.at(s3d.material(s3d.box("codelock_box", 110, 44, 155), *KEYPAD), x=230, y=-322, z=759))
    parts.append(s3d.at(s3d.material(s3d.box("codelock_led", 42, 14, 24), *LED), x=230, y=-344, z=871))
    parts.append(s3d.at(s3d.material(s3d.wedge("slanted_hood", 960, 660, 100), *STEEL), z=1640))
    return s3d.assembly("tc_sheet_metal_clad", *parts)
