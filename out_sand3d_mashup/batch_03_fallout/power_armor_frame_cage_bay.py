"""Reinforced steel-cage wasteland power-armor lockup frame (1920x1540x2820mm)."""
import sand3d as s3d

FRAME = ("painted_metal", "#6E4A36")
TRIM = ("painted_metal", "#3C3E40")
STEEL = ("steel", "#2B2F34")
CHROME = ("chrome", "#CBD2D8")
LAMP = ("light", "#FFE49A")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_plate", 1920, 1540, 96), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("foot_pad_l", 340, 480, 32), *TRIM), x=-320, y=-120, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("foot_pad_r", 340, 480, 32), *TRIM), x=320, y=-120, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("upright_l", 160, 180, 2540), *FRAME), x=-840, y=180, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("upright_r", 160, 180, 2540), *FRAME), x=840, y=180, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("rear_brace", 1680, 90, 220), *FRAME), y=240, z=1297))
    parts.append(s3d.at(s3d.material(s3d.box("overhead_gantry", 2000, 320, 200), *FRAME), y=120, z=2620))
    parts.append(s3d.at(s3d.material(s3d.box("cantilever_boom", 420, 1108, 140), *TRIM), y=-140, z=2640))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hoist_chain_l", 36, 460), *CHROME), x=-240, y=-120, z=2180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hoist_chain_r", 36, 460), *CHROME), x=240, y=-120, z=2180))
    parts.append(s3d.at(s3d.material(s3d.box("work_lamp", 480, 90, 36), *LAMP), y=-240, z=2604))
    parts.append(s3d.at(s3d.material(s3d.box("clamp_arm_l", 320, 90, 90), *TRIM), x=-620, y=-40, z=1635))
    parts.append(s3d.at(s3d.material(s3d.box("clamp_arm_r", 320, 90, 90), *TRIM), x=620, y=-40, z=1635))
    parts.append(s3d.at(s3d.material(s3d.box("tool_tray", 380, 240, 48), *STEEL), x=740, y=-140, z=980))
    return s3d.assembly("power_armor_frame_cage_bay", *parts)
