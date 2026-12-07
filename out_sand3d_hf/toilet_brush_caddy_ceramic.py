"""Ceramic bathroom toilet brush holder and brush handle 130x130x410mm, floor z=0.

12-facet white cylindrical ceramic holder cup (d=130mm h=170mm, hollowed interior,
s3d.facets(12), ceramic #F4F5F6) capped by a stainless splash disc collar
(brushed_steel #B2BAC0) and vertical brush handle rod (d=22mm, z=170..410mm).
"""
import sand3d as s3d

W, D, H = 130, 130, 410

PIECE_META = {
    "dynamic_root": True,
    "root_node": "toilet_brush_caddy",
    "mass_kg": {"toilet_brush_caddy": 1.2},
    "colliderMode": "box",
    "root_extras": {"propRole": "toilet_brush_caddy", "socketType": "prop", "contactDots": []},
}


def build():
    cup = s3d.extrude("toilet_brush_caddy", s3d.polygon(12, 130), 170)
    cup = s3d.cut(cup, s3d.at(s3d.extrude("cup_hole", s3d.polygon(12, 116), 174), z=0))
    cup = s3d.at(cup, z=0)
    s3d.material(cup, "ceramic", color="#F4F5F6")

    collar = s3d.extrude("splash_collar", s3d.polygon(12, 134), 24)
    collar = s3d.at(collar, z=166)
    s3d.material(collar, "brushed_steel", color="#B2BAC0")

    handle = s3d.extrude("brush_handle", s3d.polygon(12, 22), 240)
    handle = s3d.at(handle, z=170)
    s3d.material(handle, "brushed_steel", color="#B2BAC0")

    return s3d.assembly("toilet_brush_caddy_ceramic", cup, collar, handle)
