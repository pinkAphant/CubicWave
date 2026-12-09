"""Towable wasteland mesh satellite dish trailer with crank-up mast."""
import sand3d as s3d

STEEL = ("steel", "#52565C")
RUBBER = ("rubber", "#222426")
DISH = ("brushed_steel", "#8C9298")
FEED = ("painted_metal", "#C8A032")


def build():
    parts = []
    # Single-axle trailer frame seated at z=0
    with s3d.facets(12):
        for side, wx in [("left", -1020), ("right", 1020)]:
            wheel = s3d.at(s3d.material(s3d.cylinder(f"trailer_tire_{side}", 420, 120), *RUBBER), x=wx, y=0, z=210, ry=90)
            parts.append(wheel)
        axle = s3d.at(s3d.material(s3d.cylinder("trailer_axle", 60, 2040), *STEEL), x=-1020, y=0, z=210, ry=90)
        parts.append(axle)

    tongue = s3d.at(s3d.material(s3d.box("trailer_tongue", 80, 1200, 80), *STEEL), x=0, y=-780, z=210)
    tongue_post = s3d.at(s3d.material(s3d.box("tongue_jack_post", 80, 80, 210), *STEEL), x=0, y=-1320, z=0)
    tongue_leg = s3d.at(s3d.material(s3d.box("tongue_leg", 80, 80, 210), *STEEL), x=0, y=-240, z=0)
    parts.extend([tongue, tongue_post, tongue_leg])

    # Crank-up mast
    with s3d.facets(12):
        mast = s3d.at(s3d.material(s3d.cylinder("crank_mast", 110, 1400), *STEEL), x=0, y=0, z=290)
        parts.append(mast)

    # 1800 mm parabolic dish (revolved profile) + tripod feedhorn
    with s3d.facets(18):
        dish_profile = s3d.poly([(0, 0), (200, 20), (450, 90), (750, 220), (900, 320), (880, 340), (730, 240), (430, 110), (180, 40), (0, 20)])
        dish = s3d.at(s3d.material(s3d.revolve("parabolic_dish", dish_profile, angle=360), *DISH), x=0, y=0, z=1550)
        parts.append(dish)

        feed_arm = s3d.at(s3d.material(s3d.cylinder("feed_strut_1", 24, 620), *STEEL), x=0, y=0, z=1620, rx=28)
        feed_arm2 = s3d.at(s3d.material(s3d.cylinder("feed_strut_2", 24, 620), *STEEL), x=0, y=0, z=1620, rx=-28)
        feed_arm3 = s3d.at(s3d.material(s3d.cylinder("feed_strut_3", 24, 620), *STEEL), x=0, y=0, z=1620, ry=28)
        feed_horn = s3d.at(s3d.material(s3d.cone("feed_horn", 140, 180, d2=40), *FEED), x=0, y=0, z=2220)
        parts.extend([feed_arm, feed_arm2, feed_arm3, feed_horn])

    return s3d.assembly("sat_dish_trailer_mesh", *parts)
