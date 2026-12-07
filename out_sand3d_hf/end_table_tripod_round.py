"""end_table_tripod_round — 480x480x560 mm round mid-century tripod side table,
16-facet walnut disc top with recessed tray dish, three splayed tapered birch
legs meeting a central brass hub, floor z=0."""
import math
import sand3d as s3d

WALNUT = ("walnut", "#5D3C24")
BIRCH = ("birch", "#CAA87A")
BRASS = ("brass", "#C79A3B")
DELTA = 12.0  # leg splay from vertical, deg


def build():
    parts = []
    with s3d.facets(16):
        top = s3d.at(s3d.cylinder("walnut_disc_top", 480, 28), z=532)
    with s3d.facets(10):
        cutter = s3d.at(s3d.cylinder("tray_dish_cut", 420, 12), z=548)
    top = s3d.cut(top, cutter)
    parts.append(s3d.material(top, *WALNUT))

    with s3d.facets(8):
        for i in range(3):
            phi = math.radians(90 + i * 120)
            r0 = 150.0
            leg = s3d.at(s3d.cone(f"splayed_leg_{i}", 34, 521, d2=22),
                         x=math.cos(phi) * r0, y=math.sin(phi) * r0, z=0,
                         rx=DELTA, rz=90 + math.degrees(phi) + 180)
            parts.append(s3d.material(leg, *BIRCH))

    with s3d.facets(6):
        hub = s3d.at(s3d.cylinder("brass_mounting_hub", 90, 44), z=488)
    parts.append(s3d.material(hub, *BRASS))
    return s3d.assembly("end_table_tripod_round", *parts)
