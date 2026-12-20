"""Seven-candle spiral candelabra with stepped helical brackets."""
import math
import sand3d as s3d

WIDTH = 420
DEPTH = 420
HEIGHT = 1180
STEEL = ("steel", "#202328")
BRACKET = ("painted_metal", "#32363E")
CERAMIC = ("ceramic", "#EFE9DA")
FLAME = ("light", "#FF9424")


def build():
    parts = []
    with s3d.facets(6):
        parts.append(s3d.material(s3d.cylinder("heavy_hexagonal_base", 420, 48), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_collar", 150, 42), *STEEL), z=48))
        parts.append(s3d.at(s3d.material(s3d.cylinder("central_candelabra_column", 54, 1000), *STEEL), z=90))
        parts.append(s3d.at(s3d.material(s3d.cone("column_finial", 70, 90, d2=12), *STEEL), z=1090))
    for i in range(7):
        angle = i * 2 * math.pi / 7
        radius = 145
        height = 300 + i * 105
        x = round(radius * math.cos(angle))
        y = round(radius * math.sin(angle))
        parts.append(s3d.at(s3d.material(s3d.box(f"stepped_helical_arm_{i + 1}", 220, 28, 24), *BRACKET), x=round(x / 2), y=round(y / 2), z=height, rz=round(math.degrees(angle))))
        with s3d.facets(6):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"ceramic_candle_{i + 1}", 42, 120), *CERAMIC), x=x, y=y, z=height + 24))
            parts.append(s3d.at(s3d.material(s3d.cone(f"candle_flame_{i + 1}", 24, 50, d2=8), *FLAME), x=x, y=y, z=height + 144))
    return s3d.assembly("sd_gothic_candelabra_spiral_tower_seven", *parts)
