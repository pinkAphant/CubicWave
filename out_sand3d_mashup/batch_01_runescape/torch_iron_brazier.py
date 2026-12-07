"""Lumbridge Castle wrought-iron standing fire brazier (540x540x1560mm)."""
import sand3d as s3d

SHAFT_MAT = ('steel', '#2E3138')
BASE_MAT = ('rock', '#646870')
FLAME_MAT = ('light', '#FF6B1A')


def build():
    parts = []
    with s3d.facets(16):
        b1 = s3d.cone("brazier_foot", 520, 120, 340)
        col = s3d.at(s3d.cylinder("brazier_col", 110, 960), z=120)
        bowl_raw = s3d.at(s3d.cone("brazier_bowl_raw", 240, 260, 520), z=1080)
        bowl_cut = s3d.at(s3d.cone("brazier_cut", 180, 210, 440), z=1150)
        bowl = s3d.cut(bowl_raw, bowl_cut)
        coals = s3d.at(s3d.dome("ember_mound", 420, 120), z=1260)
        flame = s3d.at(s3d.cone("main_flame", 240, 320, 0), z=1320)
        parts.extend([s3d.material(b1, *BASE_MAT), s3d.material(col, *SHAFT_MAT), s3d.material(bowl, *SHAFT_MAT), s3d.material(coals, *FLAME_MAT), s3d.material(flame, *FLAME_MAT)])
    return s3d.assembly("torch_iron_brazier", *parts)
