"""Round farmhouse concentric braided rug 1500x1500x16mm, floor z=0.

16-facet concentric ring construction (s3d.facets(16), 16mm thick total):
center circle (d=500mm, fabric #9C5A3C), middle tube ring (d_out=1000mm d_in=500mm,
fabric #D6C7AE), and outer braided border ring (d_out=1500mm d_in=1000mm, fabric
#4F5D4E), all bevel-chamfered 4mm on top.
"""
import sand3d as s3d

FLOOR = ("fabric", "#9C5A3C")
MIDDLE = ("fabric", "#D6C7AE")
BRAID = ("fabric", "#4F5D4E")


def build():
    floor = s3d.material(s3d.extrude("floor", s3d.polygon(16, 500), 16), *FLOOR)
    s3d.chamfer(floor, 4, "top side")
    middle = s3d.material(
        s3d.at(s3d.extrude("middle", s3d.polygon(16, 1000), 16), z=16), *MIDDLE)
    s3d.chamfer(middle, 4, "top side")
    braid = s3d.material(
        s3d.at(s3d.extrude("braid", s3d.polygon(16, 1500), 16), z=32), *BRAID)
    s3d.chamfer(braid, 4, "top side")
    return s3d.group("rug_round_braided", floor, middle, braid)
