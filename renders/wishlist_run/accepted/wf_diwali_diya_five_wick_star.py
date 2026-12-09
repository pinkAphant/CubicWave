"""Five-wick star brass Pancharti diya with glowing flames and thumb ring."""
import math
import sand3d as s3d

BRASS = ("brass", "#D9AC48")
FLAME = ("light", "#FFAA2B")


def build():
    parts = []
    with s3d.facets(12):
        # 5-pointed star tray (260 mm across)
        pts = []
        for i in range(10):
            r = 130 if i % 2 == 0 else 62
            a = math.radians(90 + i * 36)
            pts.append((round(r * math.cos(a)), round(r * math.sin(a))))
        tray = s3d.extrude("star_tray", s3d.poly(pts), 26)
        tray = s3d.cut(tray, s3d.at(s3d.extrude("oil_well", s3d.poly(pts), 14), z=12))
        parts.append(s3d.material(tray, *BRASS))

        # Five spouted wick cups with flames
        for i in range(5):
            a = math.radians(90 + i * 72)
            cx, cy = round(72 * math.cos(a)), round(72 * math.sin(a))
            with s3d.facets(6):
                cup = s3d.at(s3d.cylinder(f"wick_cup_{i}", 34, 22), x=cx, y=cy, z=12)
                flame = s3d.at(s3d.cone(f"flame_{i}", 16, 46), x=cx, y=cy, z=34)
            parts.append(s3d.material(cup, *BRASS))
            parts.append(s3d.material(flame, *FLAME))

        # Thumb ring handle on the rim
        with s3d.facets(8):
            ring = s3d.at(s3d.torus("thumb_ring", 44, 10), x=0, y=-108, z=26, rx=90)
        parts.append(s3d.material(ring, *BRASS))

    return s3d.assembly("wf_diwali_diya_five_wick_star", *parts)
