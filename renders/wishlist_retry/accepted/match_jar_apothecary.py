"""Clear glass apothecary match jar with cork lid, striker strip, and matches."""
import sand3d as s3d

GLASS = ("glass", "#d8eef4")
CORK = ("bark", "#a87e52")
STRIKER = ("painted_metal", "#40464c")
MATCH_WOOD = ("birch", "#f0e6d2")
MATCH_TIP = ("painted_metal", "#c9342c")


def build():
    parts = []
    with s3d.facets(12):
        jar_outer = s3d.cylinder("apothecary_jar_outer", 74, 118)
        jar_cav = s3d.at(s3d.cylinder("apothecary_jar_cavity", 60, 110), z=10)
        parts.append(s3d.material(s3d.cut(jar_outer, jar_cav), *GLASS))

        cork = s3d.at(s3d.cylinder("bark_cork_lid", 68, 34), z=118)
        parts.append(s3d.material(cork, *CORK))

    striker = s3d.at(s3d.box("side_striker_strip", 10, 22, 72), x=37, z=24)
    parts.append(s3d.material(striker, *STRIKER))

    with s3d.facets(4):
        for i in range(4):
            mx = -12 + i * 8
            my = -6 + (i % 2) * 12
            shaft = s3d.at(s3d.cylinder(f"match_shaft_{i}", 10, 92), x=mx, y=my, z=10)
            tip = s3d.at(s3d.cylinder(f"match_tip_{i}", 10, 14), x=mx, y=my, z=102)
            parts.extend([
                s3d.material(shaft, *MATCH_WOOD),
                s3d.material(tip, *MATCH_TIP),
            ])

    return s3d.assembly("match_jar_apothecary", *parts)
