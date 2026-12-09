"""Bavarian stoneware stein with hinged pewter lid (150x130x260 mm)."""
import sand3d as s3d

CERAMIC = ("ceramic", "#e8e2d4")
COBALT = ("ceramic", "#2b4a8c")
STEEL = ("brushed_steel", "#9ea6ae")


def build():
    with s3d.facets(12):
        body = s3d.at(s3d.material(s3d.cylinder("stein_body", 110, 190), *CERAMIC), z=0)
        band = s3d.at(s3d.material(s3d.cylinder("cobalt_band", 116, 26), *COBALT), z=120)
        lid = s3d.at(s3d.material(s3d.cone("pewter_lid", 116, 70, d2=20), *STEEL), z=190)
    handle = s3d.at(s3d.material(s3d.box("stein_handle", 40, 22, 120), *CERAMIC), x=75, z=60)
    s3d.at(handle, rx=0)
    s3d.joint("lid_hinge", lid, on=s3d.bbox(body, "+X+Z"), kind="revolute", axis="X", range=(0, 90))
    return s3d.assembly("wf_euro_pewter_lid_stein", body, band, lid, handle)
