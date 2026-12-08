import sand3d as s3d

WIDTH = 320
DEPTH = 240
HEIGHT = 380
TRAY = ("light", "#38bdf8")
BOTTLE = ("glass", "#15803d")
SPARK = ("light", "#ffe45e")


def build():
    parts = []
    tray = s3d.material(s3d.box("glowing_acrylic_tray", 320, 240, 24), *TRAY)
    tray = s3d.cut(tray, s3d.at(s3d.box("tray_recess_cutter", 290, 210, 18), z=14))
    parts.append(s3d.at(tray, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tray_front_lip", 320, 12, 34), *TRAY), y=-114, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("tray_back_lip", 320, 12, 34), *TRAY), y=114, z=20))
    with s3d.facets(8):
        bottle_profile = s3d.poly([(0, 0), (67, 0), (72, 18), (72, 190), (62, 225), (29, 265), (25, 326), (0, 326)])
        parts.append(s3d.at(s3d.material(s3d.revolve("magnum_champagne_bottle", bottle_profile), *BOTTLE), z=14))
        parts.append(s3d.at(s3d.material(s3d.cylinder("champagne_foil_neck", 58, 50), "brass", "#e5c158"), z=294))
        for i, side in enumerate((-1, 1)):
            wand = s3d.wire(f"sparkler_wand_{i}", [(side * 70, 0, 170), (side * 105, 0, 255), (side * 120, 0, 368)], 10)
            parts.append(s3d.material(wand, "steel", "#aab4bd"))
            star = s3d.wire(f"fizzing_sparkler_star_{i}", [(side * 145, 0, 353), (side * 95, 0, 368)], 12)
            parts.append(s3d.material(star, *SPARK))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"sparkler_tip_{i}", 24), *SPARK), x=side * 120, z=356))
    return s3d.assembly("party_sparkler_bottle_tray", *parts)
