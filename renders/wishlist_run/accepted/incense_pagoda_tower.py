"""Three-tier miniature ceramic pagoda incense burner seated at z=0 with upturned eaves and vented roof spire."""
import sand3d as s3d

CERAMIC = ("ceramic", "#686A6E")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pagoda_base", 96, 18), *CERAMIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pagoda_tier1", 68, 34), *CERAMIC), z=18))
        parts.append(s3d.at(s3d.material(s3d.cone("pagoda_eave1", 98, 22, d2=48), *CERAMIC), z=52))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pagoda_tier2", 48, 28), *CERAMIC), z=74))
        parts.append(s3d.at(s3d.material(s3d.cone("pagoda_eave2", 76, 20, d2=32), *CERAMIC), z=102))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pagoda_tier3", 32, 24), *CERAMIC), z=122))
        parts.append(s3d.at(s3d.material(s3d.cone("pagoda_spire", 44, 32, d2=10), *CERAMIC), z=146))
        parts.append(s3d.at(s3d.material(s3d.sphere("pagoda_jewel", 14), *BRASS), z=174))
    return s3d.assembly("incense_pagoda_tower", *parts)
