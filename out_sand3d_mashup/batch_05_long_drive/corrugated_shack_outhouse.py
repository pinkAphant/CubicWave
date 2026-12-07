"""Narrow corrugated steel desert outhouse with vent pipe and wooden door (1150x1150x2380 mm)."""
import sand3d as s3d

GALV = ("brushed_steel", "#8C9298")
PINE = ("pine", "#886A48")
PIPE = ("steel", "#45484C")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("floor", 1120, 1120, 80), *PINE))
    parts.append(s3d.at(s3d.material(s3d.box("wl", 28, 1080, 2080), *GALV), x=-545, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wr", 28, 1080, 2080), *GALV), x=545, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wb", 1090, 28, 1980), *GALV), y=545, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("door", 780, 38, 1880), *PINE), y=-545, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("roof", 1260, 1320, 28), *GALV), z=2140, rx=-8))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("vent_pipe", 88, 520), *PIPE), x=320, y=380, z=1860))
    asm = s3d.assembly("corrugated_shack_outhouse", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
