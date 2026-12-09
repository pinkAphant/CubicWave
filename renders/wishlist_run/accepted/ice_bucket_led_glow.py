"""Translucent glowing bottle-service ice bucket with LED base and ice cubes."""
import sand3d as s3d

PLASTIC = ("plastic", "#e2f0f6")
LED = ("light", "#48e8ff")
ICE = ("snow", "#eef8fc")


def build():
    parts = []
    with s3d.facets(12):
        # Glowing LED base ring seated at z=0
        led_base = s3d.at(s3d.material(s3d.cylinder("led_base_ring", 220, 16), *LED), z=0)
        # Translucent hollow ice bucket body (z=16..220)
        bucket_outer = s3d.at(s3d.material(s3d.cone("bucket_body", 176, 204, d2=220), *PLASTIC), z=16)
        bucket_cut = s3d.at(s3d.cone("bucket_cavity", 148, 190, d2=192), z=32)
        bucket = s3d.cut(bucket_outer, bucket_cut)
        parts.extend([led_base, bucket])

    # Snow ice cubes inside the bucket cavity
    for i, (cx, cy, cz) in enumerate([(-32, -24, 32), (28, -20, 32), (0, 32, 32), (-20, 10, 76), (24, 14, 76), (0, -10, 120)]):
        cube = s3d.at(s3d.material(s3d.box(f"ice_cube_{i}", 44, 44, 44), *ICE), x=cx, y=cy, z=cz, rz=i * 17)
        parts.append(cube)

    return s3d.assembly("ice_bucket_led_glow", *parts)
