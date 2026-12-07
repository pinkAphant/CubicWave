"""Civic brass armillary sphere on a stepped marble column (1080x1080x2240 mm)."""
import sand3d as s3d

MARBLE = ("marble", "#DDD6C8")
BRASS = ("brass", "#D8A84E")
COPPER = ("copper", "#B87333")


def build():
    pedestal = s3d.join(
        s3d.chamfer(s3d.at(s3d.box("pedestal_base", 1080, 1080, 400), z=0), 20),
        s3d.chamfer(s3d.at(s3d.box("pedestal_step", 800, 800, 300), z=400), 16),
        s3d.at(s3d.box("pedestal_shaft", 620, 620, 300), z=700),
        s3d.chamfer(s3d.at(s3d.box("pedestal_neck", 520, 520, 240), z=1000), 12),
    )
    pedestal = s3d.material(pedestal, *MARBLE)

    with s3d.facets(10):
        cup = s3d.at(s3d.cylinder("cradle_cup", 200, 60), z=1240)
        bar = s3d.at(s3d.box("cradle_bar", 1000, 80, 40), z=1280)
        fork_l = s3d.at(s3d.box("cradle_fork", 40, 60, 500), x=-470, z=1260)
        fork_r = s3d.at(s3d.box("cradle_fork", 40, 60, 500), x=470, z=1260)
        ring_mer = s3d.at(s3d.torus("ring_meridian", 940, 40), z=1750, ry=90)
        ring_eq = s3d.at(s3d.torus("ring_equator", 920, 44), z=1750, rx=90)
        ring_ecl = s3d.at(s3d.torus("ring_ecliptic", 880, 36), z=1750, rx=60)
        arrow = s3d.at(s3d.cylinder("axis_arrow", 30, 1100), x=-300, z=1100, ry=32)
        tip = s3d.at(s3d.cone("arrow_tip", 70, 90), x=275, z=2020)
        sun = s3d.at(s3d.sphere("copper_sun", 180), x=13, z=1510)

    brass = [s3d.material(p, *BRASS) for p in
             (cup, bar, fork_l, fork_r, ring_eq, ring_mer, ring_ecl, arrow, tip)]
    sun = s3d.material(sun, *COPPER)
    cradle = s3d.group("ring_azimuth_spin", *brass, sun)
    s3d.joint("ring_azimuth_spin", cradle, on=s3d.bbox(pedestal, "+Z"),
              kind="revolute", axis="Z", range=(-180, 180))

    return s3d.assembly("statue_brass_armillary_plinth", pedestal, cradle)
