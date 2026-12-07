"""C12 3000x140x3000 mm interior cased segmental-arch pass-through partition seated at z=0."""
import math
import sand3d as s3d
from c12_rambler_common import box

CERAMIC = ("ceramic", "#f0ede5")
BIRCH = ("birch", "#dcd6c8")


def _extrude_xz(name, pts_xz, y0, y1, material):
    ob = s3d.at(s3d.extrude(name, s3d.poly(pts_xz), y1 - y0), rx=90, y=y1)
    return s3d.material(ob, *material)


def build():
    w, d, h = 3000, 140, 3000
    core_d = 116  # drywall core y in [-58..+58]; proud birch casing spans full 140 mm [-70..+70]
    ow = 1800
    spring_z = 2050
    crown_z = 2350
    pw = (w - ow) // 2

    parts = [
        box("left_pier", pw, core_d, h, CERAMIC, x=-(ow + pw) // 2),
        box("right_pier", pw, core_d, h, CERAMIC, x=(ow + pw) // 2),
        box("header", ow, core_d, h - crown_z, CERAMIC, x=0, z=crown_z),
    ]

    # Segmental arch spandrels filling upper corners between spring_z and crown_z
    half_w = ow / 2.0  # 900
    rise = float(crown_z - spring_z)  # 300
    rad = (half_w * half_w + rise * rise) / (2.0 * rise)  # 1500 mm radius
    cz = crown_z - rad
    steps = 8
    arc_left = []
    arc_right = []
    for k in range(steps + 1):
        x_l = -half_w + (half_w * k / steps)
        z_a = cz + math.sqrt(max(0.0, rad * rad - x_l * x_l))
        arc_left.append((round(x_l, 2), round(z_a, 2)))
        x_r = half_w * k / steps
        z_b = cz + math.sqrt(max(0.0, rad * rad - x_r * x_r))
        arc_right.append((round(x_r, 2), round(z_b, 2)))

    spandrel_l = [(-half_w, crown_z), (-half_w, spring_z)] + arc_left
    spandrel_r = [(0.0, crown_z)] + arc_right + [(half_w, crown_z)]
    parts.append(_extrude_xz("arch_spandrel_left", spandrel_l, -core_d / 2, core_d / 2, CERAMIC))
    parts.append(_extrude_xz("arch_spandrel_right", spandrel_r, -core_d / 2, core_d / 2, CERAMIC))

    # Proud birch plinth blocks + vertical casing legs + arched head trim (140 mm deep -> +12 mm proud of core)
    cas_w = 76
    plinth_h = 140
    for sx, tag in ((-1, "left"), (1, "right")):
        xc = sx * (ow // 2 + 6 + cas_w // 2)
        parts.append(box(f"plinth_block_{tag}", cas_w + 8, d, plinth_h, BIRCH, x=xc, z=0))
        parts.append(box(f"casing_leg_{tag}", cas_w, d, spring_z - plinth_h, BIRCH, x=xc, z=plinth_h))
        # Baseboard along remaining outer pier width
        bb_w = pw - cas_w - 10
        bb_x = sx * (ow // 2 + 6 + cas_w + 4 + bb_w // 2)
        parts.append(box(f"baseboard_{tag}", bb_w, d - 8, 110, BIRCH, x=bb_x, z=0))

    # Segmental arch head casing band (proud 140 mm depth, offset +6 mm clear of arch intrados)
    outer_arc = []
    inner_arc = []
    total_pts = 14
    for k in range(total_pts + 1):
        x_v = -half_w + (2.0 * half_w * k / total_pts)
        z_in = cz + math.sqrt(max(0.0, rad * rad - x_v * x_v)) + 6.0
        inner_arc.append((round(x_v, 2), round(z_in, 2)))
        outer_arc.append((round(x_v, 2), round(z_in + cas_w, 2)))
    arch_trim_pts = inner_arc + list(reversed(outer_arc))
    parts.append(_extrude_xz("casing_arch_head", arch_trim_pts, -d / 2, d / 2, BIRCH))

    return s3d.assembly("c12_rambler_part_cased_arch_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_part_cased_arch_3x3.glb")
