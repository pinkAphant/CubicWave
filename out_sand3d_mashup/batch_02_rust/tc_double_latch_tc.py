"""Wide double-latch clan tool cupboard with overhead flood bar 1080x620x1760 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#3F4B44")
STEEL = ("brushed_steel", "#687078")
RUST = ("painted_metal", "#7C442C")
LED = ("light", "#3EE065")
KEYPAD = ("plastic", "#22252A")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth_base", 1080, 620, 60), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_floor", 1080, 620, 36), *BODY), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_back", 1080, 36, 1560), *BODY), y=292, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_l", 36, 620, 1560), *BODY), x=-522, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_r", 36, 620, 1560), *BODY), x=522, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_top", 1100, 640, 40), *BODY), z=1620))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_1", 1008, 560, 28), *BODY), y=10, z=606))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_2", 1008, 560, 28), *BODY), y=10, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("door_left", 496, 30, 1466), *BODY), x=-254, y=-295, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("door_right", 496, 30, 1466), *BODY), x=254, y=-295, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 20, 36, 130), *STEEL), x=-38, y=-324, z=764))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 20, 36, 130), *STEEL), x=38, y=-324, z=764))
    for sx in (-544, 544):
        for sz in (100, 1530):
            parts.append(s3d.at(s3d.material(s3d.box(f"brace_{sx}_{sz}", 22, 90, 80), *STEEL), x=sx, y=-265, z=sz))
    parts.append(s3d.at(s3d.material(s3d.box("codelock_box", 110, 44, 155), *KEYPAD), x=270, y=-332, z=769))
    parts.append(s3d.at(s3d.material(s3d.box("codelock_led", 42, 14, 24), *LED), x=270, y=-354, z=881))
    parts.append(s3d.at(s3d.material(s3d.wedge("slanted_hood", 1120, 680, 100), *STEEL), z=1660))
    parts.append(s3d.at(s3d.material(s3d.box("side_rack_bar", 28, 500, 32), *STEEL), x=558, z=1380))
    parts.append(s3d.at(s3d.material(s3d.box("side_tool_axe", 20, 42, 420), *BODY), x=570, y=-60, z=1100))
    return s3d.assembly("tc_double_latch_tc", *parts)
