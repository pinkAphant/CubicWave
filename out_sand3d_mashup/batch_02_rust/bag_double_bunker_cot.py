"""Two-tier steel bunker bunk bed with side ladder and dual mattresses 1100x2160x1780 mm."""
import sand3d as s3d

FRAME = ("steel", "#42484E")
MATT = ("fabric", "#788068")
PILLOW = ("fabric", "#CFC8B4")


def build():
    parts = []
    for sx in (-510, 510):
        for sy in (-1040, 1040):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 54, 54, 1780), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("deck_340", 1040, 2080, 54), *FRAME), z=340))
    parts.append(s3d.at(s3d.material(s3d.box("matt_340", 990, 2020, 170), *MATT), z=394))
    parts.append(s3d.at(s3d.material(s3d.box("pillow_340", 620, 320, 90), *PILLOW), y=780, z=564))
    parts.append(s3d.at(s3d.material(s3d.box("deck_1280", 1040, 2080, 54), *FRAME), z=1280))
    parts.append(s3d.at(s3d.material(s3d.box("matt_1280", 990, 2020, 170), *MATT), z=1334))
    parts.append(s3d.at(s3d.material(s3d.box("pillow_1280", 620, 320, 90), *PILLOW), y=780, z=1504))
    parts.append(s3d.at(s3d.material(s3d.box("guard_rail", 32, 1300, 42), *FRAME), x=-510, z=1620))
    for rz in (320, 620, 920, 1220):
        parts.append(s3d.at(s3d.material(s3d.box(f"rung_{rz}", 40, 360, 30), *FRAME), x=-538, y=-640, z=rz))
    return s3d.assembly("bag_double_bunker_cot", *parts)
