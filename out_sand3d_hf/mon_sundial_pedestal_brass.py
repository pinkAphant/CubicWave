"""Classical civic park pedestal sundial (1100x1100x1380 mm): stepped octagonal
concrete base, baluster-turned marble column, circular dial table, engraved
brass hour-ring disc with 12 raised tick bars, angled brass gnomon fin."""
import math
import sand3d as s3d

CONCRETE = ("concrete", "#9A9A94")
MARBLE = ("marble", "#D8D2C4")
BRASS = ("brass", "#C9963B")


def build():
    parts = []

    with s3d.facets(8):
        base_lo = s3d.cylinder("base_lower", 1100, 100)
        base_hi = s3d.cylinder("base_upper", 880, 80)
    parts.append(s3d.material(s3d.at(base_lo, z=0), *CONCRETE))
    parts.append(s3d.material(s3d.at(base_hi, z=100), *CONCRETE))

    # baluster-turned octagonal column via 5-section loft
    sections = [(560, 180), (400, 330), (360, 640), (430, 900), (540, 1020)]
    column = s3d.loft("marble_column",
                      *[s3d.at(s3d.polygon(8, d), z=z) for d, z in sections])
    parts.append(s3d.material(column, *MARBLE))

    with s3d.facets(16):
        table = s3d.cylinder("dial_table", 680, 80)
    parts.append(s3d.material(s3d.at(table, z=1020), *MARBLE))

    with s3d.facets(16):
        disc = s3d.cylinder("hour_ring_disc", 560, 25)
    disc = s3d.at(disc, z=1100)

    ticks = []
    for k in range(12):
        a = math.radians(k * 30)
        tick = s3d.at(s3d.box(f"hour_tick_{k}", 70, 18, 12),
                      rz=k * 30, x=225 * math.cos(a), y=225 * math.sin(a), z=1125)
        ticks.append(tick)

    # angled triangular brass gnomon fin rising to z=1380
    fin = s3d.extrude("gnomon_fin", s3d.poly([(-140, 0), (140, 0), (-140, 255)]), 24)
    fin = s3d.at(fin, rx=90, x=0, y=12, z=1125)

    dial = s3d.join(disc, fin, *ticks)
    parts.append(s3d.material(dial, *BRASS))

    return s3d.assembly("mon_sundial_pedestal_brass", *parts)
