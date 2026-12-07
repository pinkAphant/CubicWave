"""Low-profile bunker tool cupboard with recessed green LED codelock 940x620x1380 mm."""
import sand3d as s3d

BODY = ("concrete", "#74777A")
STEEL = ("steel", "#454A50")
TRIM = ("painted_metal", "#5C6858")
LED = ("light", "#34E860")
KEYPAD = ("plastic", "#202327")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth_base", 940, 620, 60), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_floor", 940, 620, 36), *BODY), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_back", 940, 36, 1280), *BODY), y=292, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_l", 36, 620, 1280), *BODY), x=-452, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_r", 36, 620, 1280), *BODY), x=452, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_top", 960, 640, 40), *BODY), z=1340))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_1", 868, 560, 28), *BODY), y=10, z=508))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_2", 868, 560, 28), *BODY), y=10, z=930))
    parts.append(s3d.at(s3d.material(s3d.box("door_left", 426, 30, 1203), *BODY), x=-219, y=-295, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("door_right", 426, 30, 1203), *BODY), x=219, y=-295, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 20, 36, 130), *STEEL), x=-38, y=-324, z=632))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 20, 36, 130), *STEEL), x=38, y=-324, z=632))
    for sx in (-474, 474):
        for sz in (100, 1250):
            parts.append(s3d.at(s3d.material(s3d.box(f"brace_{sx}_{sz}", 22, 90, 80), *STEEL), x=sx, y=-265, z=sz))
    parts.append(s3d.at(s3d.material(s3d.box("codelock_box", 110, 44, 155), *KEYPAD), x=235, y=-332, z=637))
    parts.append(s3d.at(s3d.material(s3d.box("codelock_led", 42, 14, 24), *LED), x=235, y=-354, z=749))
    parts.append(s3d.at(s3d.material(s3d.box("rim_back", 960, 24, 55), *STEEL), y=310, z=1380))
    parts.append(s3d.at(s3d.material(s3d.box("rim_l", 24, 640, 55), *STEEL), x=-470, z=1380))
    parts.append(s3d.at(s3d.material(s3d.box("rim_r", 24, 640, 55), *STEEL), x=470, z=1380))
    return s3d.assembly("tc_codelock_bunker", *parts)
