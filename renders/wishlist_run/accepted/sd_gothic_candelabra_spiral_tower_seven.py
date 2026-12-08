"""Seven-candle spiral candelabra with stepped helical brackets."""
import sand3d as s3d

WIDTH = 420
DEPTH = 420
HEIGHT = 1180
STEEL = ("steel", "#202328")
BRACKET = ("painted_metal", "#32363E")
CERAMIC = ("ceramic", "#EFE9DA")
FLAME = ("light", "#FF9424")


def build():
    parts = [s3d.material(s3d.chamfer(s3d.box("heavy_hexagonal_base", 420, 420, 70), 12), *STEEL)]
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("candelabra_column", 64, 1010), *STEEL), z=70))
        for i in range(7):
            angle = i * 360 // 7
            z = 220 + i * 105
            parts.append(s3d.at(s3d.material(s3d.box(f"helical_stepped_bracket_{i}", 150, 34, 24), *BRACKET), x=105, z=z, rz=angle))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"ceramic_candle_{i}", 42, 110), *CERAMIC), x=170, z=z + 24, rz=angle))
            parts.append(s3d.at(s3d.material(s3d.cone(f"flame_{i}", 24, 46, d2=8), *FLAME), x=170, z=z + 134, rz=angle))
    return s3d.assembly("sd_gothic_candelabra_spiral_tower_seven", *parts)
