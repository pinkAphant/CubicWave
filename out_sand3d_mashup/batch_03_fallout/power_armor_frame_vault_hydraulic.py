"""Vault-Tec blue-and-yellow subterranean power-armor dock (1880x1520x2800mm)."""
import sand3d as s3d

FRAME = ("painted_metal", "#2E5482")
TRIM = ("painted_metal", "#E2B634")
STEEL = ("steel", "#2B2F34")
CHROME = ("chrome", "#CBD2D8")
LAMP = ("light", "#FFE49A")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_plate", 1880, 1520, 96), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("foot_pad_l", 340, 480, 32), *TRIM), x=-320, y=-120, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("foot_pad_r", 340, 480, 32), *TRIM), x=320, y=-120, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("upright_l", 160, 180, 2520), *FRAME), x=-820, y=180, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("upright_r", 160, 180, 2520), *FRAME), x=820, y=180, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("rear_brace", 1640, 90, 220), *FRAME), y=240, z=1288))
    parts.append(s3d.at(s3d.material(s3d.box("overhead_gantry", 1960, 320, 200), *FRAME), y=120, z=2600))
    parts.append(s3d.at(s3d.material(s3d.box("cantilever_boom", 420, 1094, 140), *TRIM), y=-140, z=2620))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hoist_chain_l", 36, 460), *CHROME), x=-240, y=-120, z=2160))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hoist_chain_r", 36, 460), *CHROME), x=240, y=-120, z=2160))
    parts.append(s3d.at(s3d.material(s3d.box("work_lamp", 480, 90, 36), *LAMP), y=-240, z=2584))
    parts.append(s3d.at(s3d.material(s3d.box("clamp_arm_l", 320, 90, 90), *TRIM), x=-600, y=-40, z=1624))
    parts.append(s3d.at(s3d.material(s3d.box("clamp_arm_r", 320, 90, 90), *TRIM), x=600, y=-40, z=1624))
    parts.append(s3d.at(s3d.material(s3d.box("tool_tray", 380, 240, 48), *STEEL), x=720, y=-140, z=980))
    return s3d.assembly("power_armor_frame_vault_hydraulic", *parts)
