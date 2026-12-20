"""Skull-base Halloween candelabra with three green-flame candles."""
import sand3d as s3d

CERAMIC = ("ceramic", "#D8D0C0")
IRON = ("steel", "#282C32")
WAX = ("plastic", "#1E1E22")
FLAME = ("light", "#5EFF6A")


def build():
    parts = []
    with s3d.facets(8):
        skull_base = s3d.at(s3d.material(s3d.sphere("faceted_skull_pedestal", 180), *CERAMIC), z=0)
        parts.append(skull_base)
        parts.append(s3d.at(s3d.material(s3d.box("skull_eye_socket_left", 34, 24, 34), *IRON), x=-34, y=-78, z=92))
        parts.append(s3d.at(s3d.material(s3d.box("skull_eye_socket_right", 34, 24, 34), *IRON), x=34, y=-78, z=92))
        parts.append(s3d.at(s3d.material(s3d.box("skull_nasal_cavity", 24, 24, 34), *IRON), y=-82, z=68))
        parts.append(s3d.at(s3d.material(s3d.cylinder("candelabra_stem", 28, 220), *IRON), z=150))
        parts.append(s3d.at(s3d.material(s3d.cylinder("iron_crown_ring", 180, 18), *IRON), z=350))
        for i, (x, y, h) in enumerate(((-65, 0, 50), (0, 0, 70), (65, 0, 50))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"black_candle_{i}", 24, h), *WAX), x=x, y=y, z=368))
            parts.append(s3d.at(s3d.material(s3d.cone(f"green_flame_{i}", 22, 32, d2=4), *FLAME), x=x, y=y, z=368 + h))
    return s3d.assembly("sd_gothic_candelabra_skull_base_sconce", *parts)
