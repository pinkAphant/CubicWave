"""Ultrasonic teardrop essential-oil diffuser with oak shell and cyan ring."""
import sand3d as s3d

OAK = ("oak", "#8F6438")
CYAN = ("light", "#64D8FF")
CHIMNEY = ("plastic", "#282C32")


def build():
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("oak_base", 142, 24), *OAK), z=0)
        lower = s3d.at(s3d.material(s3d.cone("oak_lower_shell", 142, 92, d2=104), *OAK), z=24)
        ring = s3d.at(s3d.material(s3d.cylinder("cyan_equatorial_ring", 104, 10), *CYAN), z=116)
        upper = s3d.at(s3d.material(s3d.cone("oak_upper_shell", 104, 52, d2=42), *OAK), z=126)
        chimney = s3d.at(s3d.material(s3d.tube("mist_chimney", 42, 24, 10), *CHIMNEY), z=178)
    return s3d.assembly("diffuser_teardrop_wood", base, lower, ring, upper, chimney)
