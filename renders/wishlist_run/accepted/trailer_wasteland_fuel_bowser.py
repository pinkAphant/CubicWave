"""Wasteland towable fuel bowser trailer with hand pump manifold 1680x3420x1580 mm."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4C583E")
GOLD = ("painted_metal", "#D8A424")
RUBBER = ("rubber", "#1E2024")
STEEL = ("steel", "#34383E")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-1, 1):
            wheel = s3d.at(s3d.material(s3d.cylinder(f"tire_{sx}", 620, 180), *RUBBER), x=sx * 750, y=200, z=310, ry=90)
            hub = s3d.at(s3d.material(s3d.cylinder(f"hub_{sx}", 260, 200), *STEEL), x=sx * 750, y=200, z=310, ry=90)
            parts.extend([wheel, hub])
        tongue = s3d.at(s3d.material(s3d.box("drawbar_tongue", 90, 1200, 90), *STEEL), y=-1110, z=320)
        jockey = s3d.at(s3d.material(s3d.cylinder("jockey_wheel", 180, 60), *RUBBER), x=-220, y=-1560, z=90, ry=90)
        parts.extend([tongue, jockey])

    frame = s3d.at(s3d.material(s3d.box("trailer_frame", 1420, 2200, 120), *OLIVE), z=420)
    axle = s3d.at(s3d.material(s3d.box("axle_beam", 1560, 120, 100), *STEEL), y=200, z=260)
    parts.extend([frame, axle])

    with s3d.facets(12):
        tank = s3d.at(s3d.material(s3d.cylinder("fuel_tank", 1080, 2200), *GOLD), y=1100, z=1000, rx=90)
        cap = s3d.at(s3d.material(s3d.cylinder("fill_cap", 220, 140), *STEEL), y=-100, z=1480)
        pump = s3d.at(s3d.material(s3d.box("hand_pump", 220, 220, 480), *STEEL), x=620, y=-600, z=540)
        parts.extend([tank, cap, pump])

    return s3d.assembly("trailer_wasteland_fuel_bowser", *parts)
