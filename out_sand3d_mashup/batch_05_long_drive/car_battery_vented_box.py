"""Protected black vented marine/camper battery box with nylon hold-down strap (360x235x265 mm)."""
import sand3d as s3d

BOX_BLK = ("plastic", "#24262A")
LID_BLK = ("plastic", "#2F3238")
STRAP = ("fabric", "#B88A2E")
BUCKLE = ("steel", "#8A9096")


def build():
    parts = []
    parts.append(s3d.chamfer(s3d.material(s3d.box("lower_box", 350, 225, 205), *BOX_BLK), 10))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("box_lid", 362, 238, 68), *LID_BLK), 10), z=192))
    # Side cable exit vents
    for sx in (-178, 178):
        parts.append(s3d.at(s3d.material(s3d.box(f"vent_{sx}", 16, 72, 34), *BOX_BLK), x=sx, z=196))
    # Hold-down webbing strap wrapping over lid
    parts.append(s3d.at(s3d.material(s3d.box("strap_top", 38, 246, 8), *STRAP), z=258))
    parts.append(s3d.at(s3d.material(s3d.box("strap_f", 38, 8, 255), *STRAP), y=-120, z=4))
    parts.append(s3d.at(s3d.material(s3d.box("strap_b", 38, 8, 255), *STRAP), y=120, z=4))
    parts.append(s3d.at(s3d.material(s3d.box("buckle", 48, 16, 26), *BUCKLE), y=-124, z=140))
    asm = s3d.assembly("car_battery_vented_box", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
