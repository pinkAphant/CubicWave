"""Long Drive water-cooled inline petrol, Golf and Lada.
Cast pan, block, and head, brown valve cover with four bolts, intake neck,
round air cleaner and lid, yellow filler, front pulley, eight-blade fan,
four exhaust runners, side distributor. Seated at z = 0.
"""
import sand3d as s3d

IRON = ("painted_metal", "#8A8680")
PAN = ("painted_metal", "#3E4146")
BROWN = ("painted_metal", "#5C4030")
BLACK = ("painted_metal", "#1A1A1A")
YELLOW = ("painted_metal", "#E4C21A")
STEEL = ("painted_metal", "#8E959B")
GREY = ("painted_metal", "#6A7278")


def build():
    parts = []
    add_oil_pan(parts)
    add_block(parts)
    add_head(parts)
    add_valve_cover(parts)
    add_cover_bolts(parts)
    add_intake(parts)
    add_air_cleaner(parts)
    add_oil_cap(parts)
    add_timing_cover(parts)
    add_crank_pulley(parts)
    add_fan(parts)
    add_exhaust(parts)
    add_distributor(parts)
    return s3d.assembly("tld_engine_inline", *parts)


def _box(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def _disc_y(name, x, y, z, d, length, mat, toward_neg=True):
    with s3d.facets(12):
        solid = s3d.material(s3d.cylinder(name, d, length), *mat)
    return s3d.at(solid, x=x, y=y, z=z, rx=90 if toward_neg else -90)


def _disc_x(name, x, y, z, d, length, mat, toward_neg=True):
    with s3d.facets(12):
        solid = s3d.material(s3d.cylinder(name, d, length), *mat)
    return s3d.at(solid, x=x, y=y, z=z, ry=-90 if toward_neg else 90)


def _up(name, x, y, z, d, h, mat):
    with s3d.facets(12):
        solid = s3d.material(s3d.cylinder(name, d, h), *mat)
    return s3d.at(solid, x=x, y=y, z=z)


def _six_blades(parts, prefix, x, y, z, mat):
    # Roots at 80 mm. 60° steps. Offsets are integer millimetres.
    for i, (ry, dx, dz) in enumerate((
        (0, 0, 80),
        (60, 69, 40),
        (120, 69, -40),
        (180, 0, -80),
        (240, -69, -40),
        (300, -69, 40),
    )):
        parts.append(s3d.at(
            s3d.material(s3d.box(f"{prefix}_blade_{i}", 28, 10, 78), *mat),
            x=x + dx, y=y, z=z + dz, ry=ry,
        ))


def add_oil_pan(parts):
    parts.append(_box("oil_pan", 320, 460, 60, PAN, y=30, z=0))
    parts.append(_box("crank_flange", 440, 520, 16, PAN, y=16, z=60))


def add_block(parts):
    parts.append(_box("block", 400, 540, 270, IRON, z=70))


def add_head(parts):
    parts.append(_box("head", 360, 480, 80, IRON, y=-10, z=340))


def add_valve_cover(parts):
    parts.append(_box("valve_cover", 300, 400, 36, BROWN, y=-10, z=420))


def add_cover_bolts(parts):
    for i, (x, y) in enumerate(((-110, -150), (110, -150), (-110, 140), (110, 140))):
        parts.append(_up(f"cover_bolt_{i}", x, y, 456, 16, 10, STEEL))


def add_intake(parts):
    parts.append(_box("intake", 150, 180, 36, BLACK, y=-70, z=456))
    parts.append(_up("intake_neck", 0, -70, 492, 64, 28, BLACK))


def add_air_cleaner(parts):
    parts.append(_up("cleaner_can", 0, -70, 520, 230, 32, GREY))
    parts.append(_up("cleaner_lid", 0, -70, 552, 246, 14, STEEL))


def add_oil_cap(parts):
    parts.append(_up("oil_cap", 70, 90, 456, 36, 18, YELLOW))


def add_timing_cover(parts):
    parts.append(_box("timing_cover", 300, 22, 200, PAN, y=-281, z=110))


def add_crank_pulley(parts):
    parts.append(_disc_y("crank_pulley", 0, -292, 160, 110, 26, BLACK))


def add_fan(parts):
    _six_blades(parts, "fan", 0, -318, 210, BLACK)
    parts.append(_disc_y("fan_hub", 0, -318, 210, 52, 18, STEEL))


def add_exhaust(parts):
    for i, y in enumerate((90, 160, 230, 300)):
        parts.append(_disc_x(f"exhaust_{i}", 200, y, 210, 28, 56, BLACK, toward_neg=False))
    parts.append(_box("exhaust_log", 36, 250, 40, BLACK, x=256, y=195, z=190))


def add_distributor(parts):
    parts.append(_disc_x("dizzy", 200, 80, 300, 48, 64, STEEL, toward_neg=False))
    parts.append(_up("dizzy_cap", 264, 80, 286, 36, 28, BLACK))


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/tld_engine_inline.glb")
