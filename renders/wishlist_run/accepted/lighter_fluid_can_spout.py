"""Classic yellow lighter fluid tin can seated at z=0 with flip-up nozzle spout."""
import sand3d as s3d

YELLOW = ("painted_metal", "#D8A828")
RED = ("plastic", "#C43228")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    with s3d.facets(12):
        can = s3d.at(s3d.material(s3d.cylinder("fluid_can_body", 76, 128), *YELLOW), z=0)
        rim = s3d.at(s3d.material(s3d.cylinder("can_top_rim", 76, 10), *STEEL), z=128)
        spout = s3d.at(s3d.material(s3d.cylinder("flip_nozzle_spout", 22, 20), *RED), x=14, z=138)
    return s3d.assembly("lighter_fluid_can_spout", can, rim, spout)
