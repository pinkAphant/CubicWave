"""Twin-probe walk-through radiation scanner checkpoint arch (1360x520x2180mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#48525A")
TRIM = ("painted_metal", "#D8AA2A")
STEEL = ("steel", "#2A2E34")
CONCRETE = ("concrete", "#787A74")
GLOW = ("light", "#FF4C38")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_l", 340, 520, 80), *STEEL), x=-510, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_r", 340, 520, 80), *STEEL), x=510, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("col_l", 220, 320, 1920), *BODY), x=-510, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("col_r", 220, 320, 1920), *BODY), x=510, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("header_bar", 1360, 360, 220), *TRIM), z=1960))
    parts.append(s3d.at(s3d.material(s3d.box("rad_status_bar", 870, 24, 90), *GLOW), y=-184, z=2025))
    return s3d.assembly("geiger_stand_checkpoint_arch", *parts)
