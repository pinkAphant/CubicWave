"""sd_bunny_statue_ceramic_sitting_tall — 340x380x720 mm glazed ceramic sitting bunny.

Faceted ceramic torso seated at z=0 with plump haunches, upright long ears, and a
pastel fabric neck ribbon.
"""
import sand3d as s3d

CERAMIC = ("ceramic", "#F6F2EC")
RIBBON = ("fabric", "#98D8F4")


def build():
    parts = []
    with s3d.facets(10):
        # plump haunches seated at z=0
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(
                s3d.sphere(f"haunch_{sx}", 220), *CERAMIC), x=sx * 105, y=40, z=0))
        # faceted torso
        parts.append(s3d.at(s3d.material(
            s3d.cone("torso", 240, 300, d2=170), *CERAMIC), y=20, z=120))
        # head
        parts.append(s3d.at(s3d.material(
            s3d.sphere("head", 170), *CERAMIC), y=-40, z=400))
        # upright long ears reaching z=720
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(
                s3d.box(f"ear_{sx}", 56, 40, 220), *CERAMIC),
                x=sx * 55, y=-20, z=500, rx=-8))
    # pastel neck ribbon
    parts.append(s3d.at(s3d.material(
        s3d.box("neck_ribbon", 150, 150, 34), *RIBBON), y=-20, z=390))
    return s3d.assembly("sd_bunny_statue_ceramic_sitting_tall", *parts)
