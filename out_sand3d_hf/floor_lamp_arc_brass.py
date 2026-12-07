"""Mid-century arching floor lamp, shade overhanging toward -Y (420x1020x1940 mm)."""
import math as m
import sand3d as s3d

MARBLE = ("marble", "#EAE6DF")
BRASS = ("brass", "#CFA13E")
BULB = ("light", "#FFE0A3")

BASE_Y = 340
TIP_Y = -350


def build():
    parts = []
    # Floor stability plate (gives the 420mm width) and marble drum base at +Y rear
    plate = s3d.material(s3d.box("floor_plate", 420, 100, 20), *MARBLE)
    plate = s3d.at(plate, y=BASE_Y, z=0)
    plate = s3d.chamfer(plate, 8)
    parts.append(plate)
    with s3d.facets(14):
        base = s3d.at(s3d.material(s3d.cylinder("marble_drum_base", 340, 120), *MARBLE), y=BASE_Y, z=10, rz=13)
    parts.append(base)
    # Curved brass stem: vertical rise then smooth forward arch to the tip
    pts = [(0, BASE_Y, 100), (0, BASE_Y, 1300), (0, BASE_Y, 1620)]
    for t in range(1, 6):
        a = (t / 5.0) * (m.pi / 2)
        y = BASE_Y + (TIP_Y - BASE_Y) * m.sin(a) ** 2
        z = 1620 + 90 * (1 - m.cos(a))
        pts.append((0, int(y), int(z)))
    pts.append((0, TIP_Y, 1780))
    pts.append((0, TIP_Y, 1940))
    with s3d.facets(8):
        stem = s3d.material(s3d.wire("curved_brass_stem", pts, 24, rings=2), *BRASS)
    parts.append(stem)
    # Faceted hemisphere dome shade at tip (revolved quarter-arc, true 320 diameter)
    hemi = s3d.poly([(160, 0), (139, 90), (80, 156), (0, 180)])
    with s3d.facets(12):
        shade = s3d.material(s3d.revolve("brass_dome_shade", hemi), *BRASS)
    shade = s3d.at(shade, y=TIP_Y, z=1600)
    parts.append(shade)
    with s3d.facets(8):
        bulb = s3d.material(s3d.sphere("warm_bulb", 90), *BULB)
    bulb = s3d.at(bulb, y=TIP_Y, z=1676)
    parts.append(bulb)
    return s3d.assembly("floor_lamp_arc_brass", *parts)
