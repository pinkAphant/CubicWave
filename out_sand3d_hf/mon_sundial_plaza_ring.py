"""Walk-on giant plaza sundial monument on a 6000x6000 mm tile (h=2600 mm):
12-facet concrete paving disc with radial brass hour strips, marble bench-marker
blocks along the north arc, and a sweeping sloped brushed-steel gnomon blade
with brass leading edge braced by concrete cheek fins at the south focus."""
import math
import sand3d as s3d

CONCRETE = ("concrete", "#9A9A94")
MARBLE = ("marble", "#D8D2C4")
STEEL = ("brushed_steel", "#9BA1A6")
BRASS = ("brass", "#C9963B")

SLAB_H = 100
GNOMON_Y = -1600
RUN = 1780   # 2400 * cos(42deg)
RISE = 2504  # blade crest reaches z=2600 from its embedded base


def build():
    parts = []

    with s3d.facets(12):
        slab = s3d.cylinder("plaza_slab", 6000, SLAB_H)
    parts.append(s3d.material(s3d.at(slab, z=0), *CONCRETE))

    strips = []
    for k in range(12):
        deg = 15 + k * 30
        a = math.radians(deg)
        strip = s3d.at(s3d.box(f"hour_strip_{k}", 1200, 90, 14),
                       rz=deg, x=1700 * math.cos(a), y=1700 * math.sin(a), z=SLAB_H)
        strips.append(strip)
    parts.append(s3d.material(s3d.join(strips[0], *strips[1:]), *BRASS))

    # 12 chunky marble bench-marker blocks around the north arc
    for k in range(12):
        deg = 12 + k * (156 / 11)
        a = math.radians(deg)
        block = s3d.at(s3d.chamfer(s3d.box(f"marker_block_{k}", 450, 300, 420), 20),
                       rz=deg - 90, x=2550 * math.cos(a), y=2550 * math.sin(a),
                       z=SLAB_H - 4 - 4 * (k % 2))
        parts.append(s3d.material(block, *MARBLE))

    # sloped right-triangle gnomon blade, south focus, rising northward
    blade = s3d.extrude("gnomon_blade", s3d.poly([(0, 0), (RUN, 0), (RUN, RISE)]), 160)
    blade = s3d.at(blade, rx=90, rz=90, x=-80, y=GNOMON_Y, z=SLAB_H - 4)
    parts.append(s3d.material(blade, *STEEL))

    edge = s3d.at(s3d.box("gnomon_brass_tip", 170, 60, 196),
                  x=0, y=GNOMON_Y + RUN - 40, z=2400)
    parts.append(s3d.material(edge, *BRASS))

    for side, sx in [("left", -1), ("right", 1)]:
        fin = s3d.wedge(f"cheek_fin_{side}", 200, 1100, 700)
        fin = s3d.at(fin, x=sx * 184, y=GNOMON_Y + 550, z=SLAB_H - 4)
        parts.append(s3d.material(fin, *CONCRETE))

    return s3d.assembly("mon_sundial_plaza_ring", *parts)
