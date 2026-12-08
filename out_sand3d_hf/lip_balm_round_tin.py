"""Round pocket lip salve tin with screw lid and embossed medallion."""
import sand3d as s3d

DIAMETER = 48
HEIGHT = 18
STEEL = ("brushed_steel", "#C8CFD6")
RED = ("painted_metal", "#C9424B")


def build():
    with s3d.facets(24):
        base = s3d.at(s3d.material(s3d.cylinder("tin_base", DIAMETER, 8), *STEEL), z=0)
        lid = s3d.at(s3d.material(s3d.extrude("knurled_screw_lid", s3d.polygon(24, DIAMETER), 8), *STEEL), z=8)
    with s3d.facets(6):
        medallion = s3d.at(s3d.material(s3d.cylinder("embossed_medallion_pane", 28, 2), *RED), z=16)
    return s3d.assembly("lip_balm_round_tin", base, lid, medallion)
