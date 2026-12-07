"""Olive-drab military loot crate with rubber corner bumpers and codelock 1180x640x580 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#485842")
RUBBER = ("rubber", "#26292C")
IRON = ("steel", "#3E444A")
LED = ("light", "#2CE85A")


def build():
    parts = []
    for sx in (-470, 470):
        parts.append(s3d.at(s3d.material(s3d.box(f"skid_{sx}", 110, 600, 60), *IRON), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_body", 1180, 640, 460), *BODY), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 1206, 666, 60), *BODY), z=520))
    parts.append(s3d.at(s3d.material(s3d.box("strap_1", 44, 676, 524), *IRON), x=-448, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("strap_2", 44, 676, 524), *IRON), x=448, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 36, 180, 44), *IRON), x=-608, z=290))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 36, 180, 44), *IRON), x=608, z=290))
    parts.append(s3d.at(s3d.material(s3d.box("codelock", 104, 42, 140), *IRON), y=-340, z=430))
    parts.append(s3d.at(s3d.material(s3d.box("led_ok", 38, 12, 22), *LED), y=-362, z=530))
    return s3d.assembly("box_military_green", *parts)
