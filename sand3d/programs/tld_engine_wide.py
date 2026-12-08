"""Long Drive wide petrol, Plymouth.
Wide pan and block, yellow valve covers out both sides, stacked round air
cleaner, two front pulleys, upper and lower belt runs, eight-blade fan.
Seated at z = 0.
"""
import sand3d as s3d

IRON = ("painted_metal", "#C2B49A")
PAN = ("painted_metal", "#4A463E")
YELLOW = ("painted_metal", "#E0B000")
BLACK = ("painted_metal", "#1A1A1A")
GREY = ("painted_metal", "#8A9094")
RUBBER = ("rubber", "#161616")
STEEL = ("painted_metal", "#D0D4D6")


def build():
    parts = []
    add_oil_pan(parts)
    add_block(parts)
    add_valve_covers(parts)
    add_air_cleaner(parts)
    add_pulleys(parts)
    add_belt(parts)
    add_fan(parts)
    return s3d.assembly("tld_engine_wide", *parts)


def _box(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def _disc_y(name, x, y, z, d, length, mat):
    with s3d.facets(12):
        solid = s3d.material(s3d.cylinder(name, d, length), *mat)
    return s3d.at(solid, x=x, y=y, z=z, rx=90)


def _up(name, x, y, z, d, h, mat):
    with s3d.facets(12):
        solid = s3d.material(s3d.cylinder(name, d, h), *mat)
    return s3d.at(solid, x=x, y=y, z=z)


def _six_blades(parts, prefix, x, y, z, mat):
    for i, (ry, dx, dz) in enumerate((
        (0, 0, 80),
        (60, 69, 40),
        (120, 69, -40),
        (180, 0, -80),
        (240, -69, -40),
        (300, -69, 40),
    )):
        parts.append(s3d.at(
            s3d.material(s3d.box(f"{prefix}_blade_{i}", 36, 10, 90), *mat),
            x=x + dx, y=y, z=z + dz, ry=ry,
        ))


def add_oil_pan(parts):
    parts.append(_box("oil_pan", 620, 660, 50, PAN, z=0))


def add_block(parts):
    parts.append(_box("block", 520, 580, 240, IRON, z=50))


def add_valve_covers(parts):
    left = s3d.material(s3d.box("valve_cover_l", 80, 420, 56), *YELLOW)
    right = s3d.material(s3d.box("valve_cover_r", 80, 420, 56), *YELLOW)
    parts.append(s3d.at(left, x=-250, z=300, ry=-24))
    parts.append(s3d.at(right, x=250, z=300, ry=24))
    parts.append(_box("valley", 180, 340, 28, PAN, z=300))


def add_air_cleaner(parts):
    parts.append(_up("cleaner_base", 0, -40, 330, 300, 28, GREY))
    parts.append(_up("cleaner_lid", 0, -40, 358, 250, 22, BLACK))
    parts.append(_up("cleaner_knob", 0, -40, 380, 40, 16, STEEL))


def add_pulleys(parts):
    parts.append(_disc_y("pulley_l", -150, -310, 130, 78, 28, BLACK))
    parts.append(_disc_y("pulley_r", 150, -310, 130, 78, 28, BLACK))
    parts.append(_disc_y("pulley_crank", 0, -310, 90, 96, 30, STEEL))


def add_belt(parts):
    parts.append(_box("belt_upper", 300, 10, 14, RUBBER, y=-348, z=156))
    parts.append(_box("belt_lower", 300, 10, 14, RUBBER, y=-348, z=78))


def add_fan(parts):
    _six_blades(parts, "fan", 0, -430, 200, BLACK)
    parts.append(_disc_y("fan_hub", 0, -430, 200, 56, 18, STEEL))


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/tld_engine_wide.glb")
