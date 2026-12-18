"""Stylized Bedouin stretch-tent canopy on curved timber poles with guy ropes."""
import sand3d as s3d

PINE = ("pine", "#B8884E")
FABRIC = ("fabric", "#E8DCC4")
ROPE = ("fabric", "#8C785C")

W, D, H = 3000, 2400, 2750


def build():
    parts = []
    with s3d.facets(8):
        # Four curved timber corner poles (stepped cylinders to stay well under tri budget)
        for i, (px, py) in enumerate(((-1380, -1080), (1380, -1080), (-1380, 1080), (1380, 1080))):
            pole = s3d.at(s3d.material(s3d.cylinder(f"timber_pole_{i}", 90, 2520), *PINE), x=px, y=py, z=0)
            parts.append(pole)

        # Organic draped fabric canopy: broad lower skirt + peaked upper drape
        skirt = s3d.at(s3d.material(s3d.box("canopy_skirt", W, D, 120), *FABRIC), z=2280)
        drape = s3d.at(s3d.material(s3d.wedge("canopy_peak", W, D, 350), *FABRIC), z=2400)
        parts.extend([skirt, drape])

        # Guy ropes from pole tops to ground anchors
        for i, (px, py) in enumerate(((-1380, -1080), (1380, -1080), (-1380, 1080), (1380, 1080))):
            gx = px * 1.12
            gy = py * 1.12
            rope = s3d.material(s3d.wire(f"guy_rope_{i}", [(px, py, 2340), (gx, gy, 20)], 18), *ROPE)
            parts.append(rope)

    return s3d.assembly("ev_canopy_tent_stretch_tent_pole_rig", *parts)
