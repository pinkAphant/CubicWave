"""Illuminated museum-grade power-armor display gantry (1740x1440x2740mm)."""
import sand3d as s3d

FRAME = ("painted_metal", "#C8342A")
TRIM = ("painted_metal", "#F2E6C8")
STEEL = ("steel", "#2B2F34")
CHROME = ("chrome", "#CBD2D8")
LAMP = ("light", "#FFE49A")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_plate", 1740, 1440, 96), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("foot_pad_l", 340, 480, 32), *TRIM), x=-320, y=-120, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("foot_pad_r", 340, 480, 32), *TRIM), x=320, y=-120, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("upright_l", 160, 180, 2460), *FRAME), x=-750, y=180, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("upright_r", 160, 180, 2460), *FRAME), x=750, y=180, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("rear_brace", 1500, 90, 220), *FRAME), y=240, z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("overhead_gantry", 1820, 320, 200), *FRAME), y=120, z=2540))
    parts.append(s3d.at(s3d.material(s3d.box("cantilever_boom", 420, 1036, 140), *TRIM), y=-140, z=2560))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hoist_chain_l", 36, 460), *CHROME), x=-240, y=-120, z=2100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hoist_chain_r", 36, 460), *CHROME), x=240, y=-120, z=2100))
    parts.append(s3d.at(s3d.material(s3d.box("work_lamp", 480, 90, 36), *LAMP), y=-240, z=2524))
    parts.append(s3d.at(s3d.material(s3d.box("clamp_arm_l", 320, 90, 90), *TRIM), x=-530, y=-40, z=1589))
    parts.append(s3d.at(s3d.material(s3d.box("clamp_arm_r", 320, 90, 90), *TRIM), x=530, y=-40, z=1589))
    parts.append(s3d.at(s3d.material(s3d.box("tool_tray", 380, 240, 48), *STEEL), x=650, y=-140, z=980))
    return s3d.assembly("power_armor_frame_showcase_lit", *parts)
