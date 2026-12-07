"""90-degree curved warehouse gravity roller conveyor turn (1400x1400x820 mm).

Arc inner/outer yellow rail guards on three tripod legs, 11 tapered conical steel
rollers spanned radially between the guards.
"""
import sand3d as s3d
import math

YELLOW = ("painted_metal", "#E4B020")
STEEL = ("brushed_steel", "#C4CCD2")
GREY = ("painted_metal", "#7A828A")

N = 16


def arc_band(r0, r1, name, height=120):
    pts = []
    for i in range(N + 1):
        a = math.radians(i * 90.0 / N)
        pts.append((r0 * math.cos(a), r0 * math.sin(a)))
    for i in range(N, -1, -1):
        a = math.radians(i * 90.0 / N)
        pts.append((r1 * math.cos(a), r1 * math.sin(a)))
    return s3d.material(s3d.extrude(name, s3d.poly(pts), height), *YELLOW)


def build():
    parts = []
    parts.append(s3d.at(arc_band(300, 400, "rail_inner", 96), z=700))
    parts.append(s3d.at(arc_band(1340, 1400, "rail_outer"), z=702))

    with s3d.facets(8):
        for i in range(11):
            a = math.radians(4.5 + i * 81.0 / 10)
            parts.append(s3d.at(s3d.material(s3d.cone("roller_%d" % i, 40, 1000, d2=60), *STEEL),
                                ry=90, rz=a, x=390 * math.cos(a), y=390 * math.sin(a), z=760))

    for tag, a_deg in (("a", 15), ("b", 45), ("c", 75)):
        a = math.radians(a_deg)
        x, y = 1370 * math.cos(a), 1370 * math.sin(a)
        parts.append(s3d.at(s3d.material(s3d.box("tripod_leg_" + tag, 80, 80, 700), *GREY), x=x, y=y, z=26))
        parts.append(s3d.at(s3d.material(s3d.box("leg_foot_" + tag, 140, 140, 30), *GREY), x=x, y=y, z=0))

    return s3d.assembly("ind_conveyor_turn_90", *parts)
