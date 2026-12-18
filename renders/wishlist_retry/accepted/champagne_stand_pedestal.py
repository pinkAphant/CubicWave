"""Fluted chrome tableside champagne bucket stand seated at z=0 holding a flared ice cooler and glass bottle."""
import sand3d as s3d

CHROME = ("chrome", "#C4CCD4")
GLASS = ("glass", "#2E5838")
ICE = ("snow", "#F2F7FA")


def build():
    parts = []
    with s3d.facets(12):
        # Fluted chrome pedestal base seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("pedestal_base", 340, 24), *CHROME), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("pedestal_stem", 120, 420), *CHROME), z=24)
        collar = s3d.at(s3d.material(s3d.cylinder("bucket_collar", 240, 24), *CHROME), z=444)
        parts.extend([base, stem, collar])

        # Flared ice cooler bucket (hollowed cylinder)
        bucket_outer = s3d.at(s3d.cone("bucket_outer", 180, 220, d2=300), z=468)
        bucket_cut = s3d.at(s3d.cone("bucket_cut", 150, 200, d2=270), z=488)
        bucket = s3d.material(s3d.cut(bucket_outer, bucket_cut), *CHROME)
        parts.append(bucket)

        # Ice mound inside bucket
        ice = s3d.at(s3d.material(s3d.dome("ice_mound", 220, 60), *ICE), z=488)
        parts.append(ice)

        # Flared champagne bottle seated on ice mound
        bottle_body = s3d.at(s3d.material(s3d.cylinder("bottle_body", 110, 260), *GLASS), z=548)
        bottle_shoulder = s3d.at(s3d.material(s3d.cone("bottle_shoulder", 110, 80, d2=44), *GLASS), z=808)
        parts.extend([bottle_body, bottle_shoulder])

    return s3d.assembly("champagne_stand_pedestal", *parts)
