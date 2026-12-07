"""TzHaar obsidian magma brazier with glowing lava bowl (620x620x1480mm)."""
import sand3d as s3d

SHAFT_MAT = ('rock', '#2B272E')
BASE_MAT = ('steel', '#453F4A')
FLAME_MAT = ('light', '#FF4214')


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
    return s3d.assembly("torch_tzhaar_magma", *parts)
