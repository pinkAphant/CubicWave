"""White birch Easter egg tree with 14 pastel ornaments."""
import sand3d as s3d

WIDTH = 560
DEPTH = 560
HEIGHT = 1380
POT_H = 180
TRUNK_H = 1080
BIRCH = ("birch", "#E4DDD0")
CERAMIC = ("ceramic", "#EAE4D8")
PINK = ("glossy_plastic", "#F4A8C8")
BLUE = ("glossy_plastic", "#98D8F4")
YELLOW = ("glossy_plastic", "#F4E268")


def build():
    parts = []
    with s3d.facets(6):
        parts.append(s3d.material(s3d.cone("ceramic_pot", 280, POT_H, d2=360), *CERAMIC))
        parts.append(s3d.at(s3d.material(s3d.cylinder("birch_trunk", 64, TRUNK_H), *BIRCH), z=POT_H))
        for i, (x, y, z) in enumerate([(-140, 0, 620), (140, 0, 760), (0, -140, 900), (0, 140, 1040), (-100, -100, 1180), (100, 100, 1260)]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"birch_limb_{i}", 28, 220), *BIRCH), x=x, y=y, z=z, ry=45 if x < 0 else -45))
    with s3d.facets(4):
        for i in range(14):
            angle = i * 2.4
            r = 180 if i % 2 == 0 else 120
            x = int(r * (0.5 if i % 3 == 0 else 1))
            y = int(r * (0.5 if i % 3 == 1 else 1))
            z = 520 + (i % 7) * 110
            mat = (PINK, BLUE, YELLOW)[i % 3]
            parts.append(s3d.at(s3d.material(s3d.sphere(f"pastel_egg_{i}", 70), *mat), x=x, y=y, z=z))
    return s3d.assembly("sd_egg_tree_white_birch_ornaments", *parts)
