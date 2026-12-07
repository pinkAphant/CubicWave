"""camp_firewood_rack_stacked — 1320x460x1140 mm steel firewood rack full of split oak logs.

Tubular black painted_metal U-frame cradle (raised base rails at z=120) packed
from z=140 to z=980 with 24 chunky 6-facet split logs, bark exteriors with warm
oak cut end-faces protruding at varied depths. Materials: painted_metal, steel, bark, oak.
"""
import math
import random

import sand3d as s3d

FRAME = ("painted_metal", "#2E3236")
STEEL = ("steel", "#4A4F55")
BARK = ("bark", "#5A4430")
OAK = ("oak", "#B98A4E")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "base_rail_front",
    "mass_kg": {"base_rail_front": 70.0},
    "root_extras": {"propRole": "firewood_rack", "socketType": "storage", "contactDots": []},
}


def build():
    rng = random.Random(21)
    parts = []

    # raised base rails, top rails, corner posts, and feet of the U-frame
    for side, yc in (("front", -182), ("rear", 182)):
        rail = s3d.box(f"base_rail_{side}", 1320, 40, 40)
        parts.append(s3d.material(s3d.at(rail, y=yc, z=120), *FRAME))
        toprail = s3d.box(f"top_rail_{side}", 1320, 36, 36)
        parts.append(s3d.material(s3d.at(toprail, y=yc, z=1004), *FRAME))
    for tag, xc, yc in (("fw", -620, -200), ("fe", 620, -200), ("rw", -620, 200), ("re", 620, 200)):
        with s3d.facets(4):
            post = s3d.cylinder(f"corner_post_{tag}", 40, 1050)
        parts.append(s3d.material(s3d.at(post, x=xc, y=yc, z=90), *FRAME))
        with s3d.facets(4):
            foot = s3d.cylinder(f"foot_{tag}", 60, 100)
        parts.append(s3d.material(s3d.at(foot, x=xc, y=yc, z=0), *STEEL))

    # 24 chunky split logs in staggered courses, axes along Y
    layout = []
    courses = ((7, 140), (6, 240), (5, 340), (4, 440), (2, 540))
    for n, z0 in courses:
        span = (n - 1) * 176
        for j in range(n):
            layout.append((-span / 2 + j * 176 + rng.uniform(-8, 8), z0))
    for i, (xc, z0) in enumerate(layout):
        d = (140, 150, 160)[i % 3]
        ln = 420
        rho = 0.0
        cap_h = (12, 12, 16, 16, 12, 12)[min(i // 4, 5)]
        off = 6 + (i % 2) * 2
        yoff = -0.5 * i
        with s3d.facets(6):
            log = s3d.cylinder(f"split_log_{i}", d, ln)
        # log axis after rx=90, rz=rho runs along (sin rho, -cos rho, 0)
        ox = xc - math.sin(rho) * ln / 2
        oy = yoff + math.cos(rho) * ln / 2
        log = s3d.at(log, rx=90, rz=math.degrees(rho), x=ox, y=oy, z=z0 + d / 2)
        parts.append(s3d.material(log, *BARK))
        # warm oak cut-end caps swallowing each log end
        for end, sgn in (("front", 1),) if i % 6 == 0 else ():
            ex = xc + sgn * math.sin(rho) * (ln / 2 - off)
            ey = yoff - sgn * math.cos(rho) * (ln / 2 - off)
            with s3d.facets(6):
                face = s3d.cylinder(f"log_end_{i}_{end}", d + 8, cap_h)
            face = s3d.at(face, rx=90 if sgn > 0 else -90, rz=math.degrees(rho),
                          x=ex, y=ey, z=z0 + d / 2)
            parts.append(s3d.material(face, *OAK))

    return s3d.assembly("camp_firewood_rack_stacked", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/camp_firewood_rack_stacked.glb")
