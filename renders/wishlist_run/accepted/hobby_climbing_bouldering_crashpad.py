"""Foldable outdoor bouldering crashpad with shoulder straps and chalk bucket."""
import sand3d as s3d

FAB_BLUE = ("fabric", "#2A68C8")
FAB_RED = ("fabric", "#FF595E")
FOAM = ("foam", "#D8DEE6")
ALU = ("aluminium", "#C8D0D8")
CHALK = ("fabric", "#FFCA3A")

W, D, H = 1180, 920, 120


def build():
    parts = []
    # Heavy-duty ripstop crashpad shell (1180 x 920 x 120)
    parts.append(s3d.at(s3d.material(s3d.box("crashpad_base", W, D, 96), *FAB_BLUE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crashpad_top", W - 24, D - 24, 24), *FOAM), z=96))
    parts.append(s3d.at(s3d.material(s3d.box("crashpad_stripe", W - 60, 120, 12), *FAB_RED), z=108))
    # Twin padded shoulder straps on top
    for sx in (-280, 280):
        parts.append(s3d.at(s3d.material(s3d.box(f"strap_{sx}", 64, 420, 16), *FAB_RED), x=sx, y=-120, z=104))
    # Side chalk bucket
    parts.append(s3d.at(s3d.material(s3d.box("chalk_bucket", 140, 140, 110), *CHALK), x=460, y=320, z=10))
    return s3d.assembly("hobby_climbing_bouldering_crashpad", *parts)
