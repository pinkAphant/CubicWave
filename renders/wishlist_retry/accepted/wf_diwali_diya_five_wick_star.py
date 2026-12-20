"""Five-wick star brass Pancharti diya with five glowing flames and thumb ring."""
import math
import sand3d as s3d

BRASS = ("brass", "#D9AC48")
FLAME = ("light", "#FFAA2B")


def build():
    parts = []
    with s3d.facets(8):
        # 5-pointed star brass tray (260x260)
        star_pts = []
        for i in range(10):
            ang = math.radians(90 + i * 36)
            r = 130 if i % 2 == 0 else 68
            star_pts.append((int(r * math.cos(ang)), int(r * math.sin(ang))))
        tray = s3d.at(s3d.material(s3d.extrude("star_brass_tray", s3d.poly(star_pts), 24), *BRASS), z=0)
        parts.append(tray)

        # 5 spouted wick flames (z = 24..80)
        for i in range(5):
            ang = math.radians(90 + i * 72)
            fx = int(44 * math.cos(ang))
            fy = int(44 * math.sin(ang))
            flame = s3d.at(s3d.material(s3d.cone(f"diya_flame_{i}", 16, 56, d2=4), *FLAME), x=fx, y=fy, z=24)
            parts.append(flame)

        # Thumb ring handle on +Y point
        ring = s3d.at(s3d.material(s3d.torus("thumb_ring_handle", 44, 10), *BRASS), y=108, z=12, rx=90)
        parts.append(ring)

    return s3d.assembly("wf_diwali_diya_five_wick_star", *parts)
