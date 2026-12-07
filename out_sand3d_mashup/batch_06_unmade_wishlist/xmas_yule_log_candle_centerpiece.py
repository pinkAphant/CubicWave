"""Bark yule log holiday centerpiece with three pillar candles and holly berries (380x140x190 mm)."""
import sand3d as s3d

BARK = ("bark", "#54351E")
PINE = ("leaf", "#1F6130")
RED = ("glossy_plastic", "#D42626")
WAX = ("snow", "#F6F2E8")
FLAME = ("light", "#FFAE34")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("yule_log", 110, 360), *BARK), x=-180, z=55, ry=90))
        for i, (cx, ch) in enumerate(((-95, 90), (0, 120), (95, 80))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pillar_{i}", 42, ch), *WAX), x=cx, z=96))
            parts.append(s3d.at(s3d.material(s3d.cone(f"flame_{i}", 12, 22, 0), *FLAME), x=cx, z=96 + ch))
    with s3d.facets(8):
        for i, bx in enumerate((-135, -50, 45, 130)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"holly_b_{i}", 18), *RED), x=bx, y=-44, z=72))
            parts.append(s3d.at(s3d.material(s3d.box(f"holly_l_{i}", 36, 18, 8), *PINE), x=bx + 12, y=-42, z=66))
    return s3d.assembly("xmas_yule_log_candle_centerpiece", *parts)
