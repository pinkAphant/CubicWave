"""Converted 55-gallon service-bay trash drum with push-flap dome lid."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E5896")
RED = ("painted_metal", "#C82824")
STEEL = ("steel", "#34383E")


def build():
    with s3d.facets(12):
        base_ring = s3d.at(s3d.material(s3d.cylinder("drum_base_ring", 580, 24), *STEEL), z=0)
        body = s3d.at(s3d.material(s3d.cylinder("drum_body", 560, 820), *BLUE), z=24)
        rib_b = s3d.at(s3d.material(s3d.cylinder("drum_rib_b", 580, 24), *BLUE), z=220)
        rib_m = s3d.at(s3d.material(s3d.cylinder("drum_rib_m", 580, 24), *BLUE), z=440)
        rib_t = s3d.at(s3d.material(s3d.cylinder("drum_rib_t", 580, 24), *BLUE), z=660)
        lid = s3d.at(s3d.material(s3d.cylinder("push_flap_dome_lid", 580, 76), *RED), z=844)

    return s3d.assembly("station_oil_can_trash_drum", base_ring, body, rib_b, rib_m, rib_t, lid)
