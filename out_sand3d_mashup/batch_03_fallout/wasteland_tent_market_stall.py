"""Tarp-draped pipe-frame wasteland trader market stall (2800x2000x2320mm)."""
import sand3d as s3d

TARP = ("fabric", "#8E6A44")
FRAME = ("painted_metal", "#484C50")
WOOD = ("pine", "#7E6242")
STEEL = ("steel", "#34383E")
LAMP = ("light", "#FFD878")


def build():
    parts = []
    for sx in (-1320, 1320):
        for sy in (-920, 920):
            parts.append(s3d.at(s3d.material(s3d.box(f"pipe_{sx}_{sy}", 58, 58, 2180), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_desk", 2580, 640, 920), *WOOD), y=-580, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_roof", 3020, 2220, 70), *TARP), z=2180, rx=-8))
    parts.append(s3d.at(s3d.material(s3d.box("lantern_bar", 420, 60, 60), *LAMP), y=-880, z=2100))
    return s3d.assembly("wasteland_tent_market_stall", *parts)
