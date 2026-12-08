"""Miniature white ceramic toilet-bowl coffee mug with rear tank."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 134, 108, 124
WHITE = ("ceramic", "#F2F4F6")


def ellipse(w, d, z):
    return s3d.at(s3d.ellipse(w, d), z=z)


def build():
    with s3d.facets(12):
        outer = s3d.loft("toilet_bowl_outer", ellipse(54, 56, 0), ellipse(88, 86, 18), ellipse(100, 92, 76))
        cavity = s3d.loft("open_toilet_bowl_cavity", ellipse(48, 50, 12), ellipse(80, 72, 82))
        bowl = s3d.material(s3d.cut(outer, cavity), *WHITE)
        tank = s3d.at(s3d.material(s3d.box("raised_rear_tank", 64, 28, 52), *WHITE), y=40, z=62)
        lid = s3d.at(s3d.material(s3d.box("tank_lid", 64, 20, 10), *WHITE), y=40, z=114)
    with s3d.facets(8):
        handle = s3d.material(s3d.wire("curved_toilet_side_handle", [(43, 3, 62), (72, 3, 62), (74, 3, 35), (43, 3, 25)], 10, fillet=6), *WHITE)
    return s3d.assembly("mug_toilet_bowl_gag", bowl, tank, lid, handle)
