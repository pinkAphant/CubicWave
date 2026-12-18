"""340x240x360 mm bucket-style hedgehog exercise wheel with steel stand and fleece sack."""
import sand3d as s3d

MINT = ("plastic", "#42D498")
STEEL = ("steel", "#23262C")
PURPLE = ("fabric", "#9B59B6")


def build():
    parts = []
    # Steel stand base + upright post (z=0..200)
    parts.append(s3d.at(s3d.material(s3d.box("stand_base", 180, 140, 14), *STEEL), x=-80, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_post", 24, 24, 186), *STEEL), x=-80, z=14))

    # Wide mint plastic drum wheel (340 mm dia, axis along Y, center z=190)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.tube("drum_wheel", 340, 296, 160), *MINT), x=-80, y=80, z=190, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub", 64, 180), *STEEL), x=-80, y=90, z=190, rx=90))

    # Purple fleece cuddle sack beside the wheel (x=+100)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fleece_sack", 140, 120), *PURPLE), x=100, z=0))
        parts.append(s3d.at(s3d.material(s3d.dome("fleece_top", 140, 48), *PURPLE), x=100, z=120))

    return s3d.assembly("pet_hedgehog_wheel_bucket_set", *parts)
