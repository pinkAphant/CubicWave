"""Helical-coil chrome stem hookah with glass swirl vase, brass tray, and velvet hose."""
import math
import sand3d as s3d

CHROME = ("chrome", "#C2CAD2")
GLASS = ("glass", "#3A68B8")
BRASS = ("brass", "#C49C42")
VELVET = ("velvet", "#6B2442")
CLAY = ("ceramic", "#B85C38")


def build():
    parts = []
    with s3d.facets(12):
        # Weighted brass base seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("hookah_brass_base", 230, 36), *BRASS), z=0)
        parts.append(base)

        # Wide brass tray at z=36..56
        tray = s3d.at(s3d.material(s3d.cylinder("hookah_brass_tray", 210, 20), *BRASS), z=36)
        parts.append(tray)

        # Glass swirl vase at z=56..260
        vase = s3d.at(s3d.material(s3d.cone("glass_swirl_vase", 140, 204, d2=104), *GLASS), z=56)
        parts.append(vase)

        # Helical chrome coil stem rising from z=260 to z=620
        pts = []
        for i in range(13):
            t = i / 12.0
            z_c = 260 + t * 360
            ang = t * 4 * math.pi
            r = 46
            pts.append((int(round(r * math.cos(ang))), int(round(r * math.sin(ang))), int(round(z_c))))
        coil = s3d.wire("chrome_helical_stem", pts, 20)
        parts.append(s3d.material(coil, *CHROME))

        # Top clay bowl + brass mouthpiece at z=620..740
        with s3d.facets(8):
            bowl = s3d.at(s3d.material(s3d.cone("clay_bowl", 44, 56, d2=76), *CLAY), z=620)
            mouthpiece = s3d.at(s3d.material(s3d.cylinder("brass_mouthpiece", 34, 64), *BRASS), z=676)
            parts.extend([bowl, mouthpiece])

        # Velvet-wrapped hose connecting tray to lower stem
        hose_pts = [
            (90, 0, 46),
            (130, 0, 46),
            (140, 0, 120),
            (110, 0, 200),
            (56, 0, 220),
        ]
        hose = s3d.wire("velvet_hose", hose_pts, 22)
        parts.append(s3d.material(hose, *VELVET))

    return s3d.assembly("hookah_spiral_stem", *parts)
