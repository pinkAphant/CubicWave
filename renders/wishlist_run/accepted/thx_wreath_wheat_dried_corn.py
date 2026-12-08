"""Harvest braided wheat and dried Indian corn wreath."""
import math
import sand3d as s3d

WHEAT = ("oak", "#d9a05b")
CORN = ("plastic", "#b45309")
BOW = ("velvet", "#ea580c")


def build():
    parts = []
    with s3d.facets(8):
        # Wheat torus ring (outer diameter 460 mm, inner diameter 280 mm)
        ring = s3d.at(s3d.torus("wheat_wreath_ring", 370, 90), z=45)
        parts.append(s3d.material(ring, *WHEAT))

        # 4 multicolored flint-corn ears seated on the ring
        for i in range(4):
            ang = math.radians(45 + i * 90)
            cx = int(round(185 * math.cos(ang)))
            cy = int(round(185 * math.sin(ang)))
            ear = s3d.at(s3d.cylinder(f"flint_corn_ear_{i}", 44, 110), x=cx, y=cy, z=45)
            parts.append(s3d.material(ear, *CORN))

        # Burlap bow at the bottom (y = -207..-117)
        bow_l = s3d.at(s3d.box("burlap_bow_left", 60, 90, 40), x=-35, y=-162, z=25)
        bow_r = s3d.at(s3d.box("burlap_bow_right", 60, 90, 40), x=35, y=-162, z=25)
        bow_knot = s3d.at(s3d.box("burlap_bow_knot", 36, 36, 46), x=0, y=-162, z=25)
        parts.extend([
            s3d.material(bow_l, *BOW),
            s3d.material(bow_r, *BOW),
            s3d.material(bow_knot, *BOW),
        ])

    return s3d.assembly("thx_wreath_wheat_dried_corn", *parts)
