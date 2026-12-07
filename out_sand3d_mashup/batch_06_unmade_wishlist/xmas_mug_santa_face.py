"""Ceramic Santa Claus mug with white beard, red hat rim, and handle (125x95x115 mm)."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F6F3EC")
RED = ("ceramic", "#C92424")
SKIN = ("ceramic", "#F2C5A5")
NOSE = ("ceramic", "#E05A4E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("mug_body", 88, 92), *SKIN))
        parts.append(s3d.at(s3d.material(s3d.cylinder("santa_hat_rim", 92, 24), *RED), z=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hat_cuff", 94, 14), *CERAMIC), z=78))
        parts.append(s3d.at(s3d.material(s3d.sphere("santa_nose", 18), *NOSE), y=-44, z=56))
        parts.append(s3d.at(s3d.material(s3d.torus("mug_handle", 56, 14), *RED), x=48, z=32, rx=90))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("santa_beard", 58, 22, 46), *CERAMIC), 8), y=-40, z=4))
    return s3d.assembly("xmas_mug_santa_face", *parts)
