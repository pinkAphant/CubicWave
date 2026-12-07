"""Weathered yellow diamond desert hazard warning sign mounted on twin timber posts (860x140x2280 mm)."""
import sand3d as s3d

PINE = ("pine", "#8A6D4A")
WARN_YEL = ("painted_metal", "#D6A822")
BLK = ("painted_metal", "#222428")


def build():
    parts = []
    for sx in (-160, 160):
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}", 95, 95, 2020), *PINE), x=sx, z=0))
    # 45-degree rotated diamond warning sign
    parts.append(s3d.at(s3d.material(s3d.box("diamond_plate", 620, 18, 620), *WARN_YEL), y=-58, z=1560, ry=45))
    parts.append(s3d.at(s3d.material(s3d.box("symbol_bar", 260, 10, 65), *BLK), y=-68, z=1850))
    asm = s3d.assembly("highway_sign_yellow_diamond", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
