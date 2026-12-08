"""Silent bucket-style hedgehog exercise wheel on steel stand beside a fleece cuddle sack (340x240x360 mm)."""
import sand3d as s3d

PLASTIC = ("plastic", "#42D498")
STEEL = ("steel", "#23262C")
FABRIC = ("fabric", "#9B59B6")


def build():
    parts = []
    # Steel stand base + upright post
    parts.append(s3d.at(s3d.material(s3d.box("stand_base", 180, 180, 16), *STEEL), x=-80, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_post", 24, 24, 220), *STEEL), x=-80, z=16))
    # Wide drum wheel (axis along X)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.tube("drum_wheel", 240, 200, 140), *PLASTIC), x=-150, z=240, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub", 60, 150), *PLASTIC), x=-150, z=240, ry=90))
    # Fleece cuddle sack beside the stand
    parts.append(s3d.at(s3d.material(s3d.box("fleece_sack", 140, 140, 110), *FABRIC), x=100, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("sack_fold", 144, 144, 24), *FABRIC), x=100, z=110))
    asm = s3d.assembly("pet_hedgehog_wheel_bucket_set", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
