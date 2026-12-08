import sand3d as s3d

WIDTH = 120
DEPTH = 85
HEIGHT = 24
BRASS = ("brass", "#d4a843")
VELVET = ("velvet", "#1e2226")


def build():
    parts = [s3d.at(s3d.material(s3d.box("velvet_gift_pad", 120, 85, 10), *VELVET), z=0)]
    left = [(-52, -23), (-52, 4), (-40, 24), (-22, 24), (-8, 12), (-8, 2), (-16, -5), (-8, -12), (-20, -23)]
    right = [(-x, y) for x, y in left]
    parts.append(s3d.at(s3d.material(s3d.extrude("left_jagged_half_heart", s3d.poly(left), 12), *BRASS), z=10))
    parts.append(s3d.at(s3d.material(s3d.extrude("right_jagged_half_heart", s3d.poly(right), 12), *BRASS), z=10))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.tube("left_split_keyring", 28, 20, 10), *BRASS), x=-40, y=-28, z=14))
        parts.append(s3d.at(s3d.material(s3d.tube("right_split_keyring", 28, 20, 10), *BRASS), x=40, y=-28, z=14))
    return s3d.assembly("val_keychain_pair_magnetic", *parts)
