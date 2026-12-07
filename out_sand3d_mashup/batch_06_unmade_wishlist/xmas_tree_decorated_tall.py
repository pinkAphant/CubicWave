"""Tall decorated Christmas tree in ceramic pot with star topper and ornaments (680x680x1800 mm)."""
import math
import sand3d as s3d

POT = ("ceramic", "#A82424")
TRUNK = ("bark", "#4A2E1B")
PINE = ("leaf", "#1E5E2F")
GOLD = ("brass", "#E5B83B")
RED = ("glossy_plastic", "#D62828")
BLUE = ("glossy_plastic", "#2A6FDB")
SILVER = ("chrome", "#DCE2E8")
STAR = ("light", "#FFE45E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("tree_pot", 260, 220, 320), *POT))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pot_rim", 340, 28), *POT), z=205))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tree_trunk", 95, 320), *TRUNK), z=180))
        tiers = [
            (680, 480, 120, 280),
            (560, 440, 100, 620),
            (430, 380, 80, 940),
            (300, 320, 50, 1220),
            (180, 240, 0, 1440),
        ]
        for idx, (d1, h, d2, z0) in enumerate(tiers):
            parts.append(s3d.at(s3d.material(s3d.cone(f"pine_tier_{idx}", d1, h, d2), *PINE), z=z0))
    with s3d.facets(8):
        mats = [RED, GOLD, BLUE, SILVER]
        for i in range(12):
            ang = i * (2 * math.pi / 12) + 0.25
            tier_t = (i % 4)
            r = 280 - tier_t * 58
            z_b = 340 + tier_t * 280
            bx = r * math.cos(ang)
            by = r * math.sin(ang)
            parts.append(s3d.at(s3d.material(s3d.sphere(f"bauble_{i}", 42), *mats[i % 4]), x=bx, y=by, z=z_b))
    parts.append(s3d.at(s3d.material(s3d.cylinder("star_stem", 18, 55), *GOLD), z=1665))
    parts.append(s3d.at(s3d.material(s3d.box("star_core", 75, 24, 75), *STAR), z=1705, ry=45))
    parts.append(s3d.at(s3d.material(s3d.box("star_cross", 75, 24, 75), *STAR), z=1705))
    return s3d.assembly("xmas_tree_decorated_tall", *parts)
