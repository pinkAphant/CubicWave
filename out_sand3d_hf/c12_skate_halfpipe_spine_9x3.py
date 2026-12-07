"""Concrete double-sided midi ramp with outer quarter-pipes and a central transfer spine."""
import math
import sand3d as s3d

W, D, H = 9000, 3000, 1800
SLAB_Z, R = 200, 1600
CONCRETE = ("concrete", "#d6d2c6")
CHROME = ("chrome", "#c8d0d8")

PIECE_META = {"colliderMode": "trimesh"}


def _x_prism(name, xz):
    return s3d.at(s3d.extrude(name, s3d.poly(xz), D), rx=90, y=D // 2)


def build():
    parts = [s3d.material(s3d.at(s3d.box("midi_ramp_concrete_slab", W, D, SLAB_Z), z=0), *CONCRETE)]
    for side, tag in ((-1, "west"), (1, "east")):
        curve = []
        for i in range(17):
            a = math.radians(90 * i / 16)
            curve.append((side * (2900 + round(R * math.sin(a))), SLAB_Z + round(R * (1 - math.cos(a)))))
        profile = [(side * 2900, SLAB_Z), (side * 4500, SLAB_Z), (side * 4500, H)] + list(reversed(curve[:-1]))
        parts.append(s3d.material(_x_prism(f"{tag}_outer_quarter_pipe", profile), *CONCRETE))
    crown = []
    for i in range(17):
        a = math.radians(90 * i / 16)
        crown.append((-R + round(R * math.sin(a)), SLAB_Z + round(R * (1 - math.cos(a)))))
    for i in range(1, 17):
        a = math.radians(90 * i / 16)
        crown.append((round(R * math.cos(a)), SLAB_Z + round(R * math.sin(a))))
    spine_profile = crown + [(R, SLAB_Z), (-R, SLAB_Z)]
    parts.append(s3d.material(_x_prism("back_to_back_curved_transfer_spine", spine_profile), *CONCRETE))
    with s3d.facets(12):
        for x, tag in ((-4465, "west_outer"), (0, "shared_spine"), (4465, "east_outer")):
            parts.append(s3d.material(s3d.wire(f"{tag}_chrome_coping", [(x, -1480, 1765), (x, 1480, 1765)], 70), *CHROME))
    return s3d.assembly("c12_skate_halfpipe_spine_9x3", *parts)
