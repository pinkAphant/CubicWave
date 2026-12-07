"""Salvaged barn-steel Minutemen workshop armor gantry (1800x1460x2720mm)."""
import sand3d as s3d

FRAME = ("painted_metal", "#4A5A6E")
TRIM = ("painted_metal", "#8A6A42")
STEEL = ("steel", "#2B2F34")
CHROME = ("chrome", "#CBD2D8")
LAMP = ("light", "#FFE49A")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_plate", 1800, 1460, 96), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("foot_pad_l", 340, 480, 32), *TRIM), x=-320, y=-120, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("foot_pad_r", 340, 480, 32), *TRIM), x=320, y=-120, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("upright_l", 160, 180, 2440), *FRAME), x=-780, y=180, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("upright_r", 160, 180, 2440), *FRAME), x=780, y=180, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("rear_brace", 1560, 90, 220), *FRAME), y=240, z=1251))
    parts.append(s3d.at(s3d.material(s3d.box("overhead_gantry", 1880, 320, 200), *FRAME), y=120, z=2520))
    parts.append(s3d.at(s3d.material(s3d.box("cantilever_boom", 420, 1051, 140), *TRIM), y=-140, z=2540))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hoist_chain_l", 36, 460), *CHROME), x=-240, y=-120, z=2080))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hoist_chain_r", 36, 460), *CHROME), x=240, y=-120, z=2080))
    parts.append(s3d.at(s3d.material(s3d.box("work_lamp", 480, 90, 36), *LAMP), y=-240, z=2504))
    return s3d.assembly("power_armor_frame_minutemen", *parts)
