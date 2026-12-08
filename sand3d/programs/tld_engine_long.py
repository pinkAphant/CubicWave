"""Long Drive long diesel six, Ikarus.
Long pan and block, brown cover, yellow filler, six round side covers,
injection pump, side belt, rear pipe, bell housing, front pulley, eight-blade fan.
Seated at z = 0.
"""
import sand3d as s3d

IRON = ("painted_metal", "#8E8A84")
PAN = ("painted_metal", "#3A3D42")
BROWN = ("painted_metal", "#5C4030")
BLACK = ("painted_metal", "#1A1A1A")
YELLOW = ("painted_metal", "#E4C21A")
STEEL = ("painted_metal", "#6A7378")
RUBBER = ("rubber", "#161616")


def build():
    parts = []
    add_oil_pan(parts)
    add_block(parts)
    add_cover(parts)
    add_oil_cap(parts)
    add_side_covers(parts)
    add_injection_pump(parts)
    add_belt(parts)
    add_end_pipe(parts)
    add_bell(parts)
    add_pulley(parts)
    add_fan(parts)
    return s3d.assembly("tld_engine_long", *parts)


def _box(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def _disc_y(name, x, y, z, d, length, mat, toward_neg=True):
    with s3d.facets(12):
        solid = s3d.material(s3d.cylinder(name, d, length), *mat)
    return s3d.at(solid, x=x, y=y, z=z, rx=90 if toward_neg else -90)


def _disc_x(name, x, y, z, d, length, mat):
    with s3d.facets(12):
        solid = s3d.material(s3d.cylinder(name, d, length), *mat)
    return s3d.at(solid, x=x, y=y, z=z, ry=90)


def _up(name, x, y, z, d, h, mat):
    with s3d.facets(12):
        solid = s3d.material(s3d.cylinder(name, d, h), *mat)
    return s3d.at(solid, x=x, y=y, z=z)


def _six_blades(parts, prefix, x, y, z, mat):
    for i, (ry, dx, dz) in enumerate((
        (0, 0, 70),
        (60, 61, 35),
        (120, 61, -35),
        (180, 0, -70),
        (240, -61, -35),
        (300, -61, 35),
    )):
        parts.append(s3d.at(
            s3d.material(s3d.box(f"{prefix}_blade_{i}", 24, 8, 64), *mat),
            x=x + dx, y=y, z=z + dz, ry=ry,
        ))


def add_oil_pan(parts):
    parts.append(_box("oil_pan", 300, 820, 56, PAN, y=20, z=0))


def add_block(parts):
    parts.append(_box("block", 380, 980, 250, IRON, z=56))


def add_cover(parts):
    parts.append(_box("cover", 280, 760, 28, BROWN, y=-20, z=306))


def add_oil_cap(parts):
    parts.append(_up("oil_cap", -40, -180, 334, 32, 16, YELLOW))


def add_side_covers(parts):
    n = 0
    for y in (-240, 0, 240):
        for z in (140, 230):
            parts.append(_disc_x(f"side_cover_{n}", 190, y, z, 64, 34, BLACK))
            n += 1


def add_injection_pump(parts):
    parts.append(_box("injection_pump", 70, 220, 90, STEEL, x=210, y=-300, z=80))


def add_belt(parts):
    parts.append(_box("belt_lower", 10, 520, 12, RUBBER, x=214, y=0, z=150))
    parts.append(_box("belt_upper", 10, 520, 12, RUBBER, x=214, y=0, z=240))


def add_end_pipe(parts):
    parts.append(_disc_y("end_pipe", 70, 490, 160, 90, 160, STEEL, toward_neg=False))


def add_bell(parts):
    parts.append(_disc_y("bell", 0, 470, 140, 220, 40, PAN, toward_neg=False))


def add_pulley(parts):
    parts.append(_disc_y("pulley", 0, -490, 140, 100, 26, BLACK))


def add_fan(parts):
    _six_blades(parts, "fan", 0, -516, 200, BLACK)
    parts.append(_disc_y("fan_hub", 0, -516, 200, 46, 14, STEEL))


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/tld_engine_long.glb")
