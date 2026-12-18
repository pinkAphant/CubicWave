"""Matte stoneware ultrasonic oil diffuser with oak foot ring."""
import sand3d as s3d

CERAMIC = ("ceramic", "#E6E2DA")
OAK = ("oak", "#9A6E40")
MIST = ("glass", "#F4F8FC")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("oak_foot_ring", 124, 14), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("stoneware_body", 118, 104, d2=72), *CERAMIC), z=14))
        parts.append(s3d.at(s3d.material(s3d.cone("perforated_cap", 70, 34, d2=24), *CERAMIC), z=118))
        parts.append(s3d.at(s3d.material(s3d.cone("mist_plume", 22, 16, d2=4), *MIST), z=152))
    return s3d.assembly("humidifier_ceramic_stone", *parts)
