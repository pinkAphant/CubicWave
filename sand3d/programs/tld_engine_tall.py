"""Long Drive tall diesel, IFA.
Narrow stepped block, deep pan, head, two yellow filler caps, four injector
lines, oil-filter canister, front pulley, eight-blade fan. Seated at z = 0.
"""
import sand3d as s3d

IRON = ("painted_metal", "#8E8A84")
PAN = ("painted_metal", "#3A3D42")
STEEL = ("painted_metal", "#5C656C")
BLACK = ("painted_metal", "#1A1A1A")
YELLOW = ("painted_metal", "#E4C21A")


def build():
    parts = []
    add_oil_pan(parts)
    add_block_stack(parts)
    add_head(parts)
    add_fillers(parts)
    add_injector_lines(parts)
    add_oil_filter(parts)
    add_pulley(parts)
    add_fan(parts)
    return s3d.assembly("tld_engine_tall", *parts)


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
        (0, 0, 90),
        (60, 78, 45),
        (120, 78, -45),
        (180, 0, -90),
        (240, -78, -45),
        (300, -78, 45),
    )):
        parts.append(s3d.at(
            s3d.material(s3d.box(f"{prefix}_blade_{i}", 22, 8, 110), *mat),
            x=x + dx, y=y, z=z + dz, ry=ry,
        ))


def add_oil_pan(parts):
    parts.append(_box("oil_pan", 360, 420, 80, PAN, z=0))


def add_block_stack(parts):
    parts.append(_box("block_lower", 420, 480, 240, IRON, z=80))
    parts.append(_box("block_mid", 390, 460, 200, IRON, z=320))
    parts.append(_box("block_upper", 360, 440, 180, IRON, z=520))


def add_head(parts):
    parts.append(_box("head", 320, 380, 60, STEEL, z=700))


def add_fillers(parts):
    parts.append(_up("fill_l", -55, 0, 760, 36, 28, YELLOW))
    parts.append(_up("fill_r", 55, 0, 760, 36, 28, YELLOW))


def add_injector_lines(parts):
    for i, y in enumerate((-120, -40, 40, 120)):
        parts.append(_up(f"injector_{i}", 200, y, 360, 18, 280, BLACK))


def add_oil_filter(parts):
    parts.append(_disc_y("oil_filter", 150, -240, 70, 90, 70, BLACK))


def add_pulley(parts):
    parts.append(_disc_y("pulley", 0, -240, 150, 100, 28, STEEL))
    parts.append(_box("belt", 14, 16, 100, BLACK, y=-262, z=140))


def add_fan(parts):
    _six_blades(parts, "fan", 0, -268, 240, BLACK)
    parts.append(_disc_y("fan_hub", 0, -268, 240, 52, 16, STEEL))


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/tld_engine_tall.glb")
