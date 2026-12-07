"""Freestanding 3-bar stepped oak towel stand 620x280x940mm, floor z=0."""
import sand3d as s3d

OAK = ("oak", "#A57848")

STEPS = ((651, -110, 687), (771, 0, 807), (891, 110, 927))


def build():
    parts = []
    with s3d.facets(10):
        for sx in (-290, 290):
            parts.append(s3d.material(s3d.chamfer(s3d.at(s3d.box(
                f"base_sled_{sx}", 40, 280, 36), x=sx, z=0), 8), *OAK))
        for sx in (-290, 290):
            for i, (hh, yy, _top) in enumerate(STEPS):
                parts.append(s3d.at(s3d.material(s3d.box(
                    f"side_post_{sx}_{i}", 40, 40, hh), *OAK),
                    x=sx, y=yy, z=36))
        for i, (_h, yy, top) in enumerate(STEPS):
            parts.append(s3d.material(s3d.wire(
                f"hanging_dowel_{i}", [(-297, yy, top), (297, yy, top)],
                26), *OAK))
    return s3d.assembly("towel_stand_freestanding_oak", *parts)
