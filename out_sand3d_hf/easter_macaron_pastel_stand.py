import math
import sand3d as s3d

MINT = ("ceramic", "#a7f3d0")
PINK = ("ceramic", "#f472b6")
BLUE = ("ceramic", "#bae6fd")
SPECKLE = ("ceramic", "#7c5c46")


def scallop(diameter):
    return s3d.poly([(int((diameter / 2 + (7 if i % 2 == 0 else 0)) * math.cos(i * math.pi / 4)), int((diameter / 2 + (7 if i % 2 == 0 else 0)) * math.sin(i * math.pi / 4))) for i in range(8)])


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ceramic_pedestal_foot", 170, 16), *MINT), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("continuous_central_stem", 30, 230), *MINT), z=16))
        for name, diameter, z in [("lower", 216, 72), ("middle", 152, 158), ("upper", 92, 236)]:
            parts.append(s3d.at(s3d.material(s3d.extrude(f"scalloped_{name}_ceramic_tier", scallop(diameter), 14), *MINT), z=z))
        for i, (x, y, z, d) in enumerate([(-39, 0, 250, 42), (27, 16, 250, 40), (8, -27, 250, 38)]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pink_macaron_{i}", d, 30), *PINK), x=x, y=y, z=z))
        parts.append(s3d.at(s3d.material(s3d.sphere("robin_egg_blue", 30), *BLUE), x=-52, y=35, z=172))
        parts.append(s3d.at(s3d.material(s3d.sphere("robin_egg_speck", 10), *SPECKLE), x=-57, y=25, z=190))
    return s3d.assembly("easter_macaron_pastel_stand", *parts)
