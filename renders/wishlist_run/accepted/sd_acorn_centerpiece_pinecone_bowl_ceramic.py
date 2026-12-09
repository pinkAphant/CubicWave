"""Footed ceramic bowl heaped with faceted pinecones and acorns."""
import sand3d as s3d

CERAMIC = ("ceramic", "#D86828")
BARK = ("bark", "#5E3E26")
OAK = ("oak", "#8F6238")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ceramic_foot", 180, 24), *CERAMIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("ceramic_pedestal", 180, 56, d2=320), *CERAMIC), z=24))
        parts.append(s3d.at(s3d.material(s3d.cone("ceramic_bowl", 320, 100, d2=420), *CERAMIC), z=80))
    with s3d.facets(6):
        for i, (x, y) in enumerate(((-90, -40), (0, 60), (90, -30), (-40, 0), (50, 10))):
            parts.append(s3d.at(s3d.material(s3d.cone(f"pinecone_{i}", 70, 90, d2=24), *BARK), x=x, y=y, z=150))
        for i, (x, y) in enumerate(((-120, 40), (120, 40), (0, -100), (-60, 90), (70, 90))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"acorn_{i}", 48), *OAK), x=x, y=y, z=150))
    return s3d.assembly("sd_acorn_centerpiece_pinecone_bowl_ceramic", *parts)
