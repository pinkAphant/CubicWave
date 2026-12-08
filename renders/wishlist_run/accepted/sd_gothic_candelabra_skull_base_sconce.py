"""Skull-base Halloween candelabra with three green-flame candles."""
import sand3d as s3d

CERAMIC = ("ceramic", "#D8D0C0")
IRON = ("steel", "#282C32")
WAX = ("plastic", "#1E1E22")
FLAME = ("light", "#5EFF6A")


def build():
    parts = []
    with s3d.facets(8):
        skull = s3d.at(s3d.material(s3d.sphere("faceted_skull_pedestal", 150), *CERAMIC), z=0)
        parts.append(skull)
        for x in (-60, 0, 60):
            parts.append(s3d.at(s3d.material(s3d.box(f"skull_eye_socket_{x}", 28, 24, 28), *IRON), x=x, y=-62, z=72))
        parts.append(s3d.at(s3d.material(s3d.box("skull_nasal_cavity", 24, 24, 34), *IRON), y=-64, z=42))
        parts.append(s3d.at(s3d.material(s3d.cylinder("skull_neck_collar", 90, 24), *CERAMIC), z=125))
        parts.append(s3d.at(s3d.material(s3d.cylinder("candelabra_stem", 28, 150), *IRON), z=145))
        parts.append(s3d.at(s3d.material(s3d.torus("iron_crown_ring", 220, 18), *IRON), z=285))
        for i, (x, y, h) in enumerate(((-90, 0, 105), (0, 0, 135), (90, 0, 105))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"black_candle_{i}", 28, h), *WAX), x=x, y=y, z=290))
            parts.append(s3d.at(s3d.material(s3d.cone(f"green_flame_{i}", 24, 42, d2=4), *FLAME), x=x, y=y, z=290 + h))
    return s3d.assembly("sd_gothic_candelabra_skull_base_sconce", *parts)
