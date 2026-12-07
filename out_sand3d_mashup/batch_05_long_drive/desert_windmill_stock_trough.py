"""Desert ranch windmill with pump spout feeding a galvanized stock-watering trough (1900x1650x3400 mm)."""
import sand3d as s3d

GALV = ("brushed_steel", "#969CA2")
RUST = ("steel", "#704228")
WATER = ("water", "#4D7A7E")
PINE = ("pine", "#8A6C4A")


def build():
    parts = []
    for sx, ry in ((-350, 5), (350, -5)):
        for sy, rx in ((-350, -5), (350, 5)):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 42, 42, 2850), *GALV), x=sx, y=sy, z=0, rx=rx, ry=ry))
    parts.append(s3d.at(s3d.material(s3d.box("gear_head", 160, 260, 170), *RUST), z=2830))
    for i in range(10):
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_{i}", 100, 14, 460), *GALV), y=-185, z=2910, ry=i * 36))
    parts.append(s3d.at(s3d.material(s3d.box("tail", 18, 520, 360), *RUST), y=720, z=2740))
    # Pump pipe + discharge spout feeding stock trough
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_col", 54, 2840), *RUST), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spout", 38, 420), *RUST), x=20, z=780, ry=90))
    # Galvanized oval/rectangular watering trough beside tower
    trough = s3d.at(s3d.material(s3d.box("trough_outer", 780, 1320, 520), *GALV), x=680, z=0)
    hollow = s3d.at(s3d.box("trough_cut", 720, 1260, 480), x=680, z=60)
    parts.append(s3d.cut(trough, hollow))
    parts.append(s3d.at(s3d.material(s3d.box("water_fill", 710, 1250, 360), *WATER), x=680, z=60))
    asm = s3d.assembly("desert_windmill_stock_trough", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
