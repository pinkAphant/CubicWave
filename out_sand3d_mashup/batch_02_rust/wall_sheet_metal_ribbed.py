"""Corrugated sheet-metal base wall with vertical steel channel ribs 2600x220x2600 mm."""
import sand3d as s3d

SHEET = ("painted_metal", "#58646C")
FRAME = ("steel", "#3C4248")
RUST = ("painted_metal", "#82452E")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_channel", 2600, 220, 100), *FRAME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_channel", 2600, 220, 100), *FRAME), z=2500))
    parts.append(s3d.at(s3d.material(s3d.box("sheet_core", 2580, 100, 2400), *SHEET), z=100))
    for rx in range(-1180, 1220, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"rib_{rx}", 70, 200, 2400), *(RUST if rx % 480 == 0 else SHEET)), x=rx, z=100))
    return s3d.assembly("wall_sheet_metal_ribbed", *parts)
