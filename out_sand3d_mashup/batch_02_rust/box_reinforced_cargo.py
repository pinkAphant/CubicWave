"""Reinforced steel-framed cargo chest with corner tie-down rings 1420x720x680 mm."""
import sand3d as s3d

WOOD = ("birch", "#B89464")
IRON = ("steel", "#3E444A")
RUST = ("painted_metal", "#84442C")
LED = ("light", "#34E860")


def build():
    parts = []
    for sx in (-590, 590):
        parts.append(s3d.at(s3d.material(s3d.box(f"skid_{sx}", 110, 680, 60), *IRON), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_body", 1420, 720, 510), *WOOD), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("lid_rim", 1444, 744, 54), *WOOD), z=570))
    parts.append(s3d.at(s3d.material(s3d.box("lid_crown", 1380, 600, 56), *WOOD), z=624))
    parts.append(s3d.at(s3d.material(s3d.box("strap_1", 44, 756, 574), *IRON), x=-539, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("strap_2", 44, 756, 574), *IRON), x=0, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("strap_3", 44, 756, 574), *IRON), x=539, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 36, 180, 44), *IRON), x=-728, z=315))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 36, 180, 44), *IRON), x=728, z=315))
    parts.append(s3d.at(s3d.material(s3d.box("codelock", 104, 42, 140), *IRON), y=-380, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("led_ok", 38, 12, 22), *LED), y=-402, z=580))
    return s3d.assembly("box_reinforced_cargo", *parts)
