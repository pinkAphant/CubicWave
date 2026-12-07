"""Ardougne guardhouse iron-cage hooded lantern post (480x480x1960mm)."""
import sand3d as s3d

SHAFT_MAT = ('steel', '#32363D')
BASE_MAT = ('rock', '#686C74')
FLAME_MAT = ('light', '#FFD25A')


def build():
    parts = []
    with s3d.facets(16):
        plinth = s3d.chamfer(s3d.box("post_plinth", 440, 440, 140), 14)
        post = s3d.at(s3d.cylinder("lamp_post", 78, 1360), z=140)
        base_l = s3d.at(s3d.box("lantern_base", 240, 240, 44), z=1500)
        glow = s3d.at(s3d.cylinder("lantern_glow", 150, 240), z=1544)
        roof = s3d.at(s3d.cone("lantern_roof", 340, 170, 30), z=1784)
        parts.extend([s3d.material(plinth, *BASE_MAT), s3d.material(post, *SHAFT_MAT), s3d.material(base_l, *SHAFT_MAT), s3d.material(glow, *FLAME_MAT), s3d.material(roof, *SHAFT_MAT)])
        for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
            strut = s3d.at(s3d.box("lantern_strut_%d" % i, 22, 22, 240), x=sx * 96, y=sy * 96, z=1544)
            parts.append(s3d.material(strut, *SHAFT_MAT))
    return s3d.assembly("torch_guardhouse_lantern", *parts)
