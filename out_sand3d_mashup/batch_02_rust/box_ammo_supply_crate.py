"""Military stencil ammo supply crate with recessed side handles and latch 980x540x460 mm."""
import sand3d as s3d

WOOD = ("painted_metal", "#4E5C46")
TRIM = ("painted_metal", "#3E4A38")
IRON = ("steel", "#363A3F")
STENCIL = ("painted_metal", "#D6C46A")


def build():
    parts = []
    for sx in (-370, 370):
        parts.append(s3d.at(s3d.material(s3d.box(f"skid_{sx}", 110, 500, 60), *IRON), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_body", 980, 540, 340), *WOOD), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 1006, 566, 60), *WOOD), z=400))
    parts.append(s3d.at(s3d.material(s3d.box("strap_1", 44, 576, 404), *IRON), x=-372, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("strap_2", 44, 576, 404), *IRON), x=372, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 36, 180, 44), *IRON), x=-508, z=230))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 36, 180, 44), *IRON), x=508, z=230))
    return s3d.assembly("box_ammo_supply_crate", *parts)
