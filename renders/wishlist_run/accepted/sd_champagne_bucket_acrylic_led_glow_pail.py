"""Glowing LED acrylic champagne chiller with frosted flared bucket and bottle."""
import sand3d as s3d

GLASS = ("glass", "#DCECF4")
PINK_LED = ("light", "#FF4E8A")
BOTTLE_GREEN = ("glass", "#2E5232")
FOIL = ("brass", "#D4AF37")

WIDTH = 280
DEPTH = 280
HEIGHT = 260


def build():
    parts = []
    with s3d.facets(10):
        # Flared frosted acrylic ice bucket (z=0..180, outer dia 280)
        bucket_outer = s3d.at(
            s3d.material(s3d.cone("bucket_outer", 190, 180, d2=280), *GLASS),
            z=0,
        )
        bucket_cav = s3d.at(
            s3d.cone("bucket_cav", 160, 160, d2=250),
            z=20,
        )
        bucket = s3d.cut(bucket_outer, bucket_cav)
        parts.append(bucket)

        # Pink LED glowing base uplight ring (z=0..20)
        led_base = s3d.at(
            s3d.material(s3d.cylinder("pink_led_base", 200, 20), *PINK_LED),
            z=0,
        )
        parts.append(led_base)

        # Dark green glass champagne bottle seated inside bucket (z=20..260)
        with s3d.facets(8):
            bottle_body = s3d.at(
                s3d.material(s3d.cylinder("champagne_bottle", 96, 160), *BOTTLE_GREEN),
                z=20,
            )
            bottle_shoulder = s3d.at(
                s3d.material(s3d.cone("bottle_shoulder", 96, 44, d2=34), *BOTTLE_GREEN),
                z=180,
            )
            bottle_neck = s3d.at(
                s3d.material(s3d.cylinder("bottle_neck", 34, 36), *BOTTLE_GREEN),
                z=224,
            )
            foil_cap = s3d.at(
                s3d.material(s3d.cylinder("foil_cap", 38, 24), *FOIL),
                z=236,
            )
            parts.extend([bottle_body, bottle_shoulder, bottle_neck, foil_cap])

    return s3d.assembly("sd_champagne_bucket_acrylic_led_glow_pail", *parts)
