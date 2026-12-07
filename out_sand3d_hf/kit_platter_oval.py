"""kit_platter_oval — large oval serving platter with carved basin and navy pinstripe rim."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F7F4EE")
NAVY = ("ceramic", "#26456E")


def build():
    parts = []
    with s3d.facets(8):
        lo = s3d.at(s3d.ellipse(280, 170), z=0)
        hi = s3d.at(s3d.ellipse(360, 240), z=32)
        body = s3d.loft("oval_platter_body", lo, hi)
        basin = s3d.at(s3d.extrude("basin_tool", s3d.ellipse(300, 190), 20), z=12)
        body = s3d.cut(body, basin)
        parts.append(s3d.material(body, *CERAMIC))
        blo = s3d.at(s3d.ellipse(348, 228), z=20)
        bhi = s3d.at(s3d.ellipse(360, 240), z=28)
        stripe = s3d.loft("navy_pinstripe_rim", blo, bhi)
        stripe_hole = s3d.at(s3d.extrude("stripe_hole_tool", s3d.ellipse(336, 216), 12), z=18)
        stripe = s3d.cut(stripe, stripe_hole)
        parts.append(s3d.material(stripe, *NAVY))
    return s3d.assembly("kit_platter_oval", *parts)
