"""Fluted chrome tableside champagne bucket stand seated at z=0 holding a flared ice cooler and glass bottle."""
import sand3d as s3d

CHROME = ("chrome", "#C4CCD4")
GLASS = ("glass", "#2E5838")
ICE = ("snow", "#F4FAFF")


def build():
    parts = []
    with s3d.facets(8):
        # Fluted chrome pedestal base seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("pedestal_base", 340, 24), *CHROME), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("pedestal_stem", 120, 320), *CHROME), z=24)
        collar = s3d.at(s3d.material(s3d.cylinder("bucket_collar", 220, 24), *CHROME), z=344)
        parts.extend([base, stem, collar])

        # Flared ice cooler bucket (hollowed via shell)
        bucket_outer = s3d.at(s3d.material(s3d.cone("ice_cooler_bucket", 180, 240, d2=320), *CHROME), z=368)
        bucket_cut = s3d.at(s3d.cylinder("bucket_cavity", 280, 220), z=408)
        bucket = s3d.cut(bucket_outer, bucket_cut)
        parts.append(bucket)

        # Ice mound inside bucket
        ice = s3d.at(s3d.material(s3d.dome("ice_mound", 260, 60), *ICE), z=408)
        parts.append(ice)

        # Fluted glass champagne bottle rising to z=820
        with s3d.facets(6):
            bottle_body = s3d.at(s3d.material(s3d.cylinder("champagne_bottle", 110, 260), *GLASS), z=420)
            bottle_shoulder = s3d.at(s3d.material(s3d.cone("bottle_shoulder", 110, 80, d2=36), *GLASS), z=680)
            bottle_neck = s3d.at(s3d.material(s3d.cylinder("bottle_neck", 36, 60), *GLASS), z=760)
            parts.extend([bottle_body, bottle_shoulder, bottle_neck])

    return s3d.assembly("champagne_stand_pedestal", *parts)
