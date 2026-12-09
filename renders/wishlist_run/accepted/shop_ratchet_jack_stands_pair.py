"""shop_ratchet_jack_stands_pair — 480x240x380 mm pair of 3-ton ratcheting jack stands.

Two pyramidal painted_metal (#c82824) welded bases with notched steel (#383c42) Y-saddle posts and locking pawls.
"""
import sand3d as s3d

RED = ("painted_metal", "#c82824")
STEEL = ("steel", "#383c42")


def _stand(prefix, x):
    parts = []
    # pyramidal welded base: 150 x 150 x 60
    parts.append(s3d.material(s3d.at(s3d.box(f"{prefix}_base", 150, 150, 60), x=x, z=0), *RED))
    # notched Y-saddle post: 40 x 40 x 240 with a 24 mm top notch
    post = s3d.at(s3d.box(f"{prefix}_post", 40, 40, 240), x=x, z=60)
    notch = s3d.at(s3d.box(f"{prefix}_notch", 24, 60, 40), x=x, z=260)
    parts.append(s3d.material(s3d.cut(post, notch), *STEEL))
    # locking pawl on the post front face
    parts.append(s3d.material(s3d.at(s3d.box(f"{prefix}_pawl", 24, 16, 60), x=x, y=-28, z=180), *STEEL))
    return parts


def build():
    parts = []
    parts += _stand("stand_l", -165)
    parts += _stand("stand_r", 165)
    return s3d.assembly("shop_ratchet_jack_stands_pair", *parts)
