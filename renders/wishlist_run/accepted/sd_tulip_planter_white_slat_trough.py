"""Whitewashed slatted spring tulip planter box with 12 faceted blooms."""
import sand3d as s3d

PINE = ("pine", "#F2EEE8")
SOIL = ("soil", "#4E3828")
LEAF = ("leaf", "#4A7C32")
PINK = ("plastic", "#F46898")
YELLOW = ("plastic", "#FFE048")

W, D, H = 920, 340, 560


def build():
    parts = []
    # Footed trough box (920 x 340 x 220 at z=0..220)
    for sx in (-440, 440):
        for sy in (-150, 150):
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}_{sy}", 40, 40, 40), *PINE), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("trough_floor", 920, 340, 24), *PINE), z=40))
    for sy in (-158, 158):
        parts.append(s3d.at(s3d.material(s3d.box(f"trough_front_back_{sy}", 920, 24, 156), *PINE), y=sy, z=64))
    for sx in (-448, 448):
        parts.append(s3d.at(s3d.material(s3d.box(f"trough_end_{sx}", 24, 292, 156), *PINE), x=sx, z=64))
    # Soil bed
    parts.append(s3d.at(s3d.material(s3d.box("soil_bed", 868, 288, 40), *SOIL), z=64))

    # 12 faceted tulip blooms (6 pink, 6 yellow) on sword leaves
    with s3d.facets(6):
        for i in range(12):
            tx = -385 + i * 70
            ty = -45 if i % 2 == 0 else 45
            mat = PINK if i % 2 == 0 else YELLOW
            parts.append(s3d.at(s3d.material(s3d.box(f"tulip_stem_{i}", 14, 14, 260), *LEAF), x=tx, y=ty, z=104))
            parts.append(s3d.at(s3d.material(s3d.cone(f"tulip_bloom_{i}", 48, 110, d2=24), *mat), x=tx, y=ty, z=364))

    return s3d.assembly("sd_tulip_planter_white_slat_trough", *parts)
