"""Compact 12V motorcycle battery with translucent acid casing and L-bracket terminals (150x88x165 mm)."""
import sand3d as s3d

WHITE_CASE = ("plastic", "#D4D2C8")
BLACK_TOP = ("plastic", "#222428")
RED_CAPS = ("plastic", "#C93228")
STEEL = ("steel", "#9AA0A6")


def build():
    parts = []
    parts.append(s3d.chamfer(s3d.material(s3d.box("moto_case", 150, 88, 138), *WHITE_CASE), 4))
    parts.append(s3d.at(s3d.material(s3d.box("moto_lid", 154, 92, 16), *BLACK_TOP), z=134))
    for cx in (-50, -30, -10, 10, 30, 50):
        with s3d.facets(10):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cap_{cx}", 13, 10), *RED_CAPS), x=cx, y=14, z=148))
    # L-shaped bolted terminals
    for sx in (-56, 56):
        parts.append(s3d.at(s3d.material(s3d.box(f"term_v_{sx}", 18, 18, 22), *STEEL), x=sx, y=-28, z=144))
        parts.append(s3d.at(s3d.material(s3d.box(f"term_h_{sx}", 18, 22, 6), *STEEL), x=sx, y=-24, z=160))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("vent_nipple", 8, 18), *RED_CAPS), x=76, y=24, z=140, ry=90))
    asm = s3d.assembly("car_battery_motorcycle_12v", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
