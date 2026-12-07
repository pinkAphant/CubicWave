"""kit_bowl_cereal — chunky mustard/cream ceramic cereal bowl, 160 mm dia x 76 mm."""
import sand3d as s3d

MUSTARD = ("ceramic", "#E8C15A")
CREAM = ("ceramic", "#F7F4EC")


def build():
    parts = []
    with s3d.facets(12):
        foot = s3d.at(s3d.cylinder("bowl_foot_ring", 92, 12), z=0)
        parts.append(s3d.material(foot, *MUSTARD))
        body = s3d.at(s3d.cone("tapered_bowl_body", 104, 64, d2=160), z=12)
        cavity = s3d.at(s3d.cone("bowl_cavity_tool", 76, 52, d2=128), z=24)
        body = s3d.cut(body, cavity)
        parts.append(s3d.material(body, *MUSTARD))
        liner = s3d.at(s3d.cone("cream_interior_liner", 73, 50, d2=125), z=25)
        parts.append(s3d.material(liner, *CREAM))
    return s3d.assembly("kit_bowl_cereal", *parts)
