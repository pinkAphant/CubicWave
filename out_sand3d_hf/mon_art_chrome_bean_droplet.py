"""Faceted chrome twin-bean civic arch with a clear central walk-under void."""
import math
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 6000, 3000, 3400
CHROME = ("chrome", "#D8E1E5")
CONCRETE = ("concrete", "#343B40")


def kidney_bridge():
    outer = []
    inner = []
    for i in range(9):
        a = math.pi - math.pi * i / 8
        outer.append((int(round(2300 * math.cos(a))), int(round(1800 + 1600 * math.sin(a)))))
    for i in range(9):
        a = math.pi * i / 8
        inner.append((int(round(1100 * math.cos(a))), int(round(1800 + 1200 * math.sin(a)))))
    return s3d.at(s3d.extrude("thick_faceted_chrome_kidney_bridge", s3d.poly(outer + inner), 1400), y=700, rx=90)


def build():
    parts = [s3d.material(s3d.chamfer(s3d.at(s3d.box("flush_dark_concrete_plaza_pad", 6000, 3000, 120), z=0), 70), *CONCRETE)]
    with s3d.facets(16):
        for side in (-1, 1):
            lobe = s3d.loft(f"bulbous_chrome_ovoid_lobe_{side}",
                            s3d.at(s3d.circle(900), x=side * 1700, z=120),
                            s3d.at(s3d.circle(1200), x=side * 1700, z=600),
                            s3d.at(s3d.circle(1200), x=side * 1700, z=1350),
                            s3d.at(s3d.circle(900), x=side * 1700, z=2050),
                            s3d.at(s3d.circle(500), x=side * 1700, z=2400))
            parts.append(s3d.material(lobe, *CHROME))
        parts.append(s3d.material(kidney_bridge(), *CHROME))
    return s3d.assembly("mon_art_chrome_bean_droplet", *parts)
