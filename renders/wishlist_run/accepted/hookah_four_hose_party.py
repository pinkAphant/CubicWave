"""Four-hose VIP party brass hookah seated at z=0 with wide glass vase, four radial hose adapters, and ceramic phunnel bowl."""
import sand3d as s3d

BRASS = ("brass", "#C49C42")
GLASS = ("glass", "#C92A7A")
CERAMIC = ("ceramic", "#282C30")
HOSE = ("rubber", "#1E2024")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hookah_foot", 280, 24), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("glass_vase", 180, 260, d2=240), *GLASS), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stem_collar", 110, 40), *BRASS), z=284))
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_stem", 48, 420), *BRASS), z=324))
        parts.append(s3d.at(s3d.material(s3d.cone("phunnel_bowl", 48, 76, d2=110), *CERAMIC), z=744))
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"hose_port_{i}", 24, 60), *BRASS), x=0, y=0, z=380 + i * 60, rx=90, rz=i * 90))
    return s3d.assembly("hookah_four_hose_party", *parts)
