"""Chunky ceramic tea mug wearing a ribbed knit sweater cozy with wooden coaster."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F4F4F0")
COZY = ("fabric", "#C94A24")
OAK = ("oak", "#9C6B3B")
TAG = ("fabric", "#E8DCC4")


def build():
    parts = []
    with s3d.facets(12):
        coaster = s3d.at(s3d.material(s3d.cylinder("oak_coaster", 130, 12), *OAK), z=0)
        mug = s3d.at(s3d.material(s3d.cylinder("ceramic_mug", 92, 108), *CERAMIC), z=12)
        parts.extend([coaster, mug])

    with s3d.facets(8):
        handle = s3d.at(s3d.material(s3d.torus("ceramic_handle", 56, 12), *CERAMIC), x=52, z=66, rx=90)
        parts.append(handle)

    with s3d.facets(6):
        cozy = s3d.at(s3d.material(s3d.cylinder("knit_cozy_sleeve", 100, 68), *COZY), z=24)
        parts.append(cozy)
        for i in range(6):
            rib = s3d.at(s3d.material(s3d.box(f"knit_rib_{i}", 8, 8, 64), *COZY), x=0, y=-48, z=26, rz=i * 60)
            parts.append(rib)

    tag = s3d.at(s3d.material(s3d.box("tea_bag_tag", 22, 4, 28), *TAG), x=-48, z=92)
    parts.append(tag)

    return s3d.assembly("cozy_tea_infuser_mug_cozy", *parts)
