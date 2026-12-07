"""Field-expedient welded-pipe military power-armor stand (1680x1360x2600mm)."""
import sand3d as s3d

FRAME = ("painted_metal", "#4E5A42")
TRIM = ("painted_metal", "#2D322A")
STEEL = ("steel", "#2B2F34")
CHROME = ("chrome", "#CBD2D8")
LAMP = ("light", "#FFE49A")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_plate", 1680, 1360, 96), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("foot_pad_l", 340, 480, 32), *TRIM), x=-320, y=-120, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("foot_pad_r", 340, 480, 32), *TRIM), x=320, y=-120, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("upright_l", 160, 180, 2320), *FRAME), x=-720, y=180, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("upright_r", 160, 180, 2320), *FRAME), x=720, y=180, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("rear_brace", 1440, 90, 220), *FRAME), y=240, z=1196))
    parts.append(s3d.at(s3d.material(s3d.box("overhead_gantry", 1760, 320, 200), *FRAME), y=120, z=2400))
    parts.append(s3d.at(s3d.material(s3d.box("cantilever_boom", 420, 979, 140), *TRIM), y=-140, z=2420))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hoist_chain_l", 36, 460), *CHROME), x=-240, y=-120, z=1960))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hoist_chain_r", 36, 460), *CHROME), x=240, y=-120, z=1960))
    parts.append(s3d.at(s3d.material(s3d.box("work_lamp", 480, 90, 36), *LAMP), y=-240, z=2384))
    return s3d.assembly("power_armor_frame_field_pipe", *parts)
