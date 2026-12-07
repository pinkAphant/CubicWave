"""Floor-mounted ladder hatch assembly with hinged steel lid and ladder rungs 1240x1240x2100 mm."""
import sand3d as s3d

FRAME = ("steel", "#454B52")
LID = ("painted_metal", "#5C6870")
RUNG = ("brushed_steel", "#7A828A")
KEYPAD = ("plastic", "#1E2024")
LED = ("light", "#32E85E")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("hatch_base_pad", 1240, 1240, 40), *FRAME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("post_-570_-570", 70, 70, 1960), *FRAME), x=-570, y=-570, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("post_-570_570", 70, 70, 1960), *FRAME), x=-570, y=570, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("post_570_-570", 70, 70, 1960), *FRAME), x=570, y=-570, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("post_570_570", 70, 70, 1960), *FRAME), x=570, y=570, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("top_frame_f", 1240, 90, 100), *FRAME), y=-575, z=1980))
    parts.append(s3d.at(s3d.material(s3d.box("top_frame_b", 1240, 90, 100), *FRAME), y=575, z=1980))
    parts.append(s3d.at(s3d.material(s3d.box("top_frame_l", 90, 1060, 100), *FRAME), x=-575, z=1980))
    parts.append(s3d.at(s3d.material(s3d.box("top_frame_r", 90, 1060, 100), *FRAME), x=575, z=1980))
    parts.append(s3d.at(s3d.material(s3d.box("hatch_lid", 1040, 1040, 44), *LID), z=2056))
    parts.append(s3d.at(s3d.material(s3d.box("ladder_rail_l", 36, 48, 1980), *RUNG), x=-210, y=480, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("ladder_rail_r", 36, 48, 1980), *RUNG), x=210, y=480, z=40))
    for rz in range(220, 1920, 260):
        parts.append(s3d.at(s3d.material(s3d.box(f"rung_{rz}", 420, 32, 28), *RUNG), y=480, z=rz))
    parts.append(s3d.at(s3d.material(s3d.box("codelock_pad", 100, 40, 140), *KEYPAD), x=300, y=-640, z=1940))
    parts.append(s3d.at(s3d.material(s3d.box("codelock_led", 36, 12, 20), *LED), x=300, y=-660, z=2040))
    return s3d.assembly("door_ladder_hatch_frame", *parts)
