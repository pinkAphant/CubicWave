"""Apothecary glass counter jar with cork stopper and rolled filter tips."""
import sand3d as s3d

GLASS = ("glass", "#d8eef4")
BARK = ("bark", "#a87e52")
FABRIC = ("fabric", "#eee8d8")

WIDTH = 84
DEPTH = 84
HEIGHT = 118


def build():
    with s3d.facets(12):
        jar_outer = s3d.at(
            s3d.material(s3d.cylinder("glass_jar_outer", 84, 92), *GLASS),
            z=0,
        )
        jar_cavity = s3d.at(
            s3d.cylinder("glass_jar_cavity", 72, 84),
            z=10,
        )
        jar = s3d.cut(jar_outer, jar_cavity)

        cork = s3d.at(
            s3d.material(s3d.cylinder("bark_cork_stopper", 56, 26), *BARK),
            z=92,
        )

    with s3d.facets(6):
        tips = []
        for i, (tx, ty) in enumerate(((-14, -10), (14, -10), (0, 14))):
            tip = s3d.at(
                s3d.material(s3d.cylinder(f"fabric_filter_tip_{i}", 20, 68), *FABRIC),
                x=tx,
                y=ty,
                z=10,
            )
            tips.append(tip)

    return s3d.assembly("filter_tip_glass_jar", jar, cork, *tips)
