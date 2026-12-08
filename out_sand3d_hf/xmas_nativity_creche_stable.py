"""Open timber Nativity stable with thatch roof, star, manger, and five figures."""
import sand3d as s3d

DARK_OAK = ("oak", "#7a4e2d")
THATCH = ("oak", "#b5895a")
CERAMIC = ("ceramic", "#e5e0d5")
STAR = ("light", "#ffe45e")


def build():
    parts = [s3d.at(s3d.material(s3d.box("stable_floor", 440, 240, 20), *DARK_OAK), z=0)]
    for x in (-195, 195):
        for y in (-90, 90):
            parts.append(s3d.at(s3d.material(s3d.box(f"timber_post_{x}_{y}", 24, 24, 185), *DARK_OAK), x=x, y=y, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("gable_tie_beam", 414, 24, 24), *DARK_OAK), y=90, z=205))
    for side in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"pitched_thatch_roof_{side}", 232, 240, 22), *THATCH), x=side * 105, z=218, ry=side * 30))
    parts.append(s3d.at(s3d.material(s3d.box("ridge_cap", 24, 240, 20), *DARK_OAK), z=290))
    star_profile = [(0, 34), (8, 11), (32, 10), (13, -3), (20, -28), (0, -13), (-20, -28), (-13, -3), (-32, 10), (-8, 11)]
    parts.append(s3d.at(s3d.material(s3d.extrude("bethlehem_star", s3d.poly(star_profile), 12), *STAR), y=-104, z=255, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("manger_base", 105, 60, 14), *DARK_OAK), y=-25, z=40))
    for side in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"manger_side_{side}", 110, 12, 40), *THATCH), y=-25 + side * 30, z=45))
        parts.append(s3d.at(s3d.material(s3d.box(f"manger_leg_{side}", 14, 50, 35), *DARK_OAK), x=side * 38, y=-25, z=20))
    figures = [(-130, -45, 76), (125, -40, 82), (-75, 45, 66), (70, 48, 68), (0, 65, 60)]
    with s3d.facets(8):
        for i, (x, y, h) in enumerate(figures):
            parts.append(s3d.at(s3d.material(s3d.cone(f"figurine_robe_{i}", 42, h, d2=24), *CERAMIC), x=x, y=y, z=20))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"figurine_head_{i}", 26), *CERAMIC), x=x, y=y, z=20 + h - 4))
    return s3d.assembly("xmas_nativity_creche_stable", *parts)
