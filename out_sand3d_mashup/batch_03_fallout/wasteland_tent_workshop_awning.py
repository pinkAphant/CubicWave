"""Rusted-sheetmetal wasteland repair workshop awning (3200x2400x2380mm)."""
import sand3d as s3d

TARP = ("fabric", "#744834")
FRAME = ("painted_metal", "#3E4246")
WOOD = ("pine", "#7E6242")
STEEL = ("steel", "#34383E")
LAMP = ("light", "#FFD878")


def build():
    parts = []
    for sx in (-1520, 1520):
        for sy in (-1120, 1120):
            parts.append(s3d.at(s3d.material(s3d.box(f"pipe_{sx}_{sy}", 58, 58, 2240), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_desk", 2980, 640, 920), *WOOD), y=-780, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_roof", 3420, 2620, 70), *TARP), z=2240, rx=-8))
    parts.append(s3d.at(s3d.material(s3d.box("lantern_bar", 420, 60, 60), *LAMP), y=-1080, z=2160))
    return s3d.assembly("wasteland_tent_workshop_awning", *parts)
