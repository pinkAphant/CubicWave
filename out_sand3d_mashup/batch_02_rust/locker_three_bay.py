"""Classic Rust three-bay steel gear locker with vented doors and top shelf 1280x560x1960 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#4C5C64")
DOOR = ("painted_metal", "#5C6E76")
STEEL = ("steel", "#363B40")
HANDLE = ("chrome", "#B8C0C8")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 1280, 560, 80), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_body", 1280, 530, 1880), *BODY), y=15, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("door_1", 390, 32, 1820), *DOOR), x=-416, y=-264, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vent_1", 286, 20, 120), *STEEL), x=-416, y=-278, z=1700))
    parts.append(s3d.at(s3d.material(s3d.box("handle_1", 24, 38, 120), *HANDLE), x=-268, y=-292, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("door_2", 390, 32, 1820), *DOOR), x=0, y=-264, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vent_2", 286, 20, 120), *STEEL), x=0, y=-278, z=1700))
    parts.append(s3d.at(s3d.material(s3d.box("handle_2", 24, 38, 120), *HANDLE), x=148, y=-292, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("door_3", 390, 32, 1820), *DOOR), x=416, y=-264, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("vent_3", 286, 20, 120), *STEEL), x=416, y=-278, z=1700))
    parts.append(s3d.at(s3d.material(s3d.box("handle_3", 24, 38, 120), *HANDLE), x=564, y=-292, z=1020))
    return s3d.assembly("locker_three_bay", *parts)
