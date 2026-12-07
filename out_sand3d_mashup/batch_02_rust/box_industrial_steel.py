"""Heavy industrial corrugated steel storage bin with forklift pockets 1320x760x740 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#54606A")
IRON = ("steel", "#3C4248")
STRIPE = ("painted_metal", "#D8A428")
LED = ("light", "#FF4238")


def build():
    parts = []
    for sx in (-540, 540):
        parts.append(s3d.at(s3d.material(s3d.box(f"skid_{sx}", 110, 720, 60), *IRON), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_body", 1320, 760, 620), *BODY), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 1346, 786, 60), *BODY), z=680))
    parts.append(s3d.at(s3d.material(s3d.box("strap_1", 44, 796, 684), *IRON), x=-501, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("strap_2", 44, 796, 684), *IRON), x=0, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("strap_3", 44, 796, 684), *IRON), x=501, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 36, 180, 44), *IRON), x=-678, z=370))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 36, 180, 44), *IRON), x=678, z=370))
    parts.append(s3d.at(s3d.material(s3d.box("codelock", 104, 42, 140), *IRON), y=-400, z=590))
    parts.append(s3d.at(s3d.material(s3d.box("led_ok", 38, 12, 22), *LED), y=-422, z=690))
    return s3d.assembly("box_industrial_steel", *parts)
