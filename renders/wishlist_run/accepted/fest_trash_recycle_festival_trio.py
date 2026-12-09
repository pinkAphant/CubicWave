"""Linked hooded festival waste, recycling, and compost station."""
import sand3d as s3d

DARK = ("painted_metal", "#1e2226")
BLUE = ("painted_metal", "#2563eb")
GREEN = ("painted_metal", "#15803d")
SIGN = ("painted_metal", "#f5f5f0")

WIDTH = 1380
DEPTH = 480
HEIGHT = 980


def build():
    parts = []
    for i, (name, mat) in enumerate((("waste", DARK), ("recycling", BLUE), ("compost", GREEN))):
        x = -460 + i * 460
        parts.append(s3d.at(s3d.material(s3d.box(f"{name}_bin", 420, 420, 760), *mat), x=x, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"{name}_hood", 440, 440, 120), *mat), x=x, z=760))
        parts.append(s3d.at(s3d.material(s3d.box(f"{name}_bottle_cutout", 120, 12, 120), *SIGN), x=x, y=-216, z=560))
    parts.append(s3d.at(s3d.material(s3d.box("festival_banner_sign", 1380, 30, 100), *SIGN), z=880))
    return s3d.assembly("fest_trash_recycle_festival_trio", *parts)
