"""spring_clamp_pair_4in — 115x86x32 mm pair of 4-inch nylon spring clamps.

Two side-by-side clamps: black nylon C-jaws (s3d.material 'plastic' #26282C)
with orange pivoting jaw pads (s3d.material 'painted_metal' #E86424) and
spring-steel wire bows.
"""
import sand3d as s3d

NYLON = ("plastic", "#26282C")
ORANGE = ("painted_metal", "#E86424")
STEEL = ("brushed_steel", "#B9BEC4")


def _clamp(name, x):
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box(f"{name}_base", 22, 86, 10), *NYLON), x=x, z=0))
    parts.append(s3d.at(s3d.material(s3d.box(f"{name}_spine", 22, 12, 32), *NYLON), x=x, y=37, z=0))
    parts.append(s3d.at(s3d.material(s3d.box(f"{name}_top", 22, 86, 10), *NYLON), x=x, z=22))
    parts.append(s3d.at(s3d.material(s3d.box(f"{name}_pad", 18, 30, 12), *ORANGE), x=x, y=-20, z=10))
    parts.append(s3d.at(s3d.material(s3d.box(f"{name}_bow", 10, 10, 10), *STEEL), x=x, y=37, z=11))
    return parts


def build():
    parts = []
    parts += _clamp("clamp_a", -46)
    parts += _clamp("clamp_b", 46)
    return s3d.assembly("spring_clamp_pair_4in", *parts)
