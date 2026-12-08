"""Pair of heavy timber car service ramps with steel wheel-stop cleats (580x960x240 mm)."""
import sand3d as s3d

PINE = ("pine", "#9A764C")
STEEL = ("steel", "#383C42")


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.wedge(f"ramp_{sx}", 260, 960, 240), x=sx * 160, z=0), *PINE))
        parts.append(s3d.material(s3d.at(s3d.box(f"cleat_{sx}", 220, 40, 40), x=sx * 160, y=-440, z=0), *STEEL))
    return s3d.assembly("junkyard_wooden_driveup_ramps", *parts)
