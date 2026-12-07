"""Carved walnut Kwanzaa kinara holding seven lit mishumaa saba candles (340x85x230 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
RED = ("glossy_plastic", "#D42626")
BLACK = ("painted_metal", "#1E2024")
GREEN = ("glossy_plastic", "#1E783B")
FLAME = ("light", "#FFAA2B")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("kinara_base", 180, 80, 22), *WALNUT), 3),
        s3d.at(s3d.material(s3d.box("kinara_stem", 36, 36, 56), *WALNUT), z=22),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("kinara_bar", 330, 32, 26), *WALNUT), 4), z=78),
    ]
    mats = [RED, RED, RED, BLACK, GREEN, GREEN, GREEN]
    with s3d.facets(8):
        for i, mat in enumerate(mats):
            cx = -135 + i * 45
            ch = 96 if i == 3 else 78
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"k_candle_{i}", 18, ch), *mat), x=cx, z=104))
            parts.append(s3d.at(s3d.material(s3d.cone(f"k_flame_{i}", 12, 20, 0), *FLAME), x=cx, z=104 + ch))
    return s3d.assembly("holiday_kinara_kwanzaa_7candle", *parts)
