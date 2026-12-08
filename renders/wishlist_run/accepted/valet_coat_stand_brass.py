"""Classic tripod-foot brass lounge coat-check tree with walnut pole and six hooks."""
import sand3d as s3d

BRASS = ("brass", "#c49c42")
WALNUT = ("walnut", "#6a482e")

WIDTH = 460
DEPTH = 460
HEIGHT = 1780


def build():
    parts = []
    with s3d.facets(8):
        # 3 splayed brass tripod feet at z=0
        for i, (fx, fy) in enumerate(((0, -200), (-173, 100), (173, 100))):
            foot = s3d.at(
                s3d.material(s3d.box(f"tripod_foot_{i}", 44, 120, 24), *BRASS),
                x=fx,
                y=fy,
                z=0,
            )
            parts.append(foot)

        # Turned walnut center pole (z=24..1720)
        pole = s3d.at(
            s3d.material(s3d.cylinder("walnut_pole", 44, 1696), *WALNUT),
            z=24,
        )
        parts.append(pole)

        # Brass finial crown at z=1720..1780
        finial = s3d.at(
            s3d.material(s3d.cone("brass_finial", 44, 60, d2=10), *BRASS),
            z=1720,
        )
        parts.append(finial)

    # 6 brass coat hooks (3 tiers x 2 sides)
    for i, hz in enumerate((1380, 1520, 1660)):
        for side, sx in (("l", -1), ("r", 1)):
            hook = s3d.at(
                s3d.material(s3d.box(f"coat_hook_{side}_{i}", 60, 16, 16), *BRASS),
                x=sx * 48,
                y=0,
                z=hz,
            )
            parts.append(hook)

    return s3d.assembly("valet_coat_stand_brass", *parts)
