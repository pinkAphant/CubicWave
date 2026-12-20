"""Footed ceramic bowl heaped with pinecones and acorns."""
import sand3d as s3d

CERAMIC = ("ceramic", "#D86828")
BARK = ("bark", "#5E3E26")
OAK = ("oak", "#8F6238")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ceramic_foot", 180, 24), *CERAMIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("ceramic_pedestal", 180, 70, d2=320), *CERAMIC), z=24))
        parts.append(s3d.at(s3d.material(s3d.cone("ceramic_bowl", 320, 126, d2=420), *CERAMIC), z=94))
    with s3d.facets(6):
        for i, (x, y, z) in enumerate([(-70, 0, 180), (0, 70, 180), (70, 0, 180), (0, -70, 180), (0, 0, 200)]):
            parts.append(s3d.at(s3d.material(s3d.cone(f"pinecone_{i}", 70, 80, d2=24), *BARK), x=x, y=y, z=z))
        for i, (x, y) in enumerate([(-110, -40), (110, -40), (-60, 100), (60, 100), (0, -110)]):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"acorn_{i}", 48), *OAK), x=x, y=y, z=172))
    return s3d.assembly("sd_acorn_centerpiece_pinecone_bowl_ceramic", *parts)
