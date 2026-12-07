"""sf_landing_pad — 6000 x 6000 x 240 mm chamfered starfighter landing pad.

Octagonal slab (6000 across flats, 1200 mm corner chamfers): grey base deck
z 0..160; recessed centre deck (octagon 4400) z 0..150, its top left 10 mm below
the base top (z 160) to avoid coplanar faces. Yellow hazard stripes on the rim top, yellow
landing circle + four approach bars on the deck, and four orange hazard
pylons (6-gon, base z 240) with yellow bands and light caps at the corners.
ONE static `pad` part.
"""
import math

import sand3d as s3d

GREY = ("painted_metal", "#8A9096")
DECK = ("painted_metal", "#5E666E")
YELLOW = ("painted_metal", "#E8C21A")
ORANGE = ("painted_metal", "#D85A2A")

# Octagon 6000 across flats, 1200 mm chamfers, corners on axes handled via pts.
OCT_OUT = [(3000, 1800), (1800, 3000), (-1800, 3000), (-3000, 1800),
           (-3000, -1800), (-1800, -3000), (1800, -3000), (3000, -1800)]
OCT_IN = [(x * 4400 / 6000, y * 4400 / 6000) for x, y in OCT_OUT]
PYLON_XY = (2300, 2300)


def build():
    parts = []
    # Base deck and recessed centre deck (top z 160).
    base = s3d.at(s3d.extrude("base_deck", s3d.poly(OCT_OUT), 160), z=0)
    parts.append(s3d.material(base, *GREY))
    centre = s3d.at(s3d.extrude("centre_deck", s3d.poly(OCT_IN), 150), z=0)
    parts.append(s3d.material(centre, *DECK))

    # Rim ring z 160..240: one box per octagon edge (edge 1200*sqrt2, radial 800).
    ring = None
    for k in range(8):
        x0, y0 = OCT_OUT[k]
        x1, y1 = OCT_OUT[(k + 1) % 8]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        cx, cy = mx * 2080 / 2400, my * 2080 / 2400
        ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
        seg = s3d.at(s3d.box(f"rim_seg_{k}", 1700, 800, 80),
                     x=cx, y=cy, z=160, rz=ang)
        ring = seg if ring is None else s3d.join(ring, seg)
    parts.append(s3d.material(ring, *GREY))

    # Yellow hazard stripes on the rim top (one per octagon edge midpoint).
    edges = []
    for k in range(8):
        x0, y0 = OCT_OUT[k]
        x1, y1 = OCT_OUT[(k + 1) % 8]
        edges.append(((x0 + x1) / 2, (y0 + y1) / 2))
    stripes = None
    for k, (mx, my) in enumerate(edges):
        ang = math.degrees(math.atan2(my, mx))
        st = s3d.at(s3d.box(f"hazard_stripe_{k}", 480, 140, 20),
                    x=mx * 5400 / 6000, y=my * 5400 / 6000, z=240, rz=ang)
        st = s3d.material(st, *YELLOW)
        stripes = st if stripes is None else s3d.join(stripes, st)
    parts.append(stripes)

    # Landing circle and four approach bars on the recessed deck.
    circle = s3d.at(s3d.extrude("landing_circle", s3d.polygon(8, 1800), 20), z=150)
    parts.append(s3d.material(circle, *YELLOW))
    bars = None
    for k, (ax, ay) in enumerate(((1, 0), (-1, 0), (0, 1), (0, -1))):
        bar = s3d.at(s3d.box(f"approach_bar_{k}", 300, 1100, 20), x=0, y=0, z=150)
        bar = s3d.at(bar, x=1400 * ax, y=1400 * ay,
                     rz=0 if ax else 90)
        bar = s3d.material(bar, *YELLOW)
        bars = bar if bars is None else s3d.join(bars, bar)
    parts.append(bars)

    # Corner hazard pylons: 6-gon posts with yellow band and light cap.
    pylons = None
    for k, (sx, sy) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))):
        post = s3d.at(s3d.extrude(f"pylon_post_{k}", s3d.polygon(6, 220), 900), z=240)
        band = s3d.at(s3d.extrude(f"pylon_band_{k}", s3d.polygon(6, 260), 160), z=740)
        cap = s3d.at(s3d.box(f"pylon_cap_{k}", 300, 300, 90), z=1140)
        unit = s3d.join(post, band, cap)
        unit = s3d.at(unit, x=PYLON_XY[0] * sx, y=PYLON_XY[1] * sy)
        pylons = unit if pylons is None else s3d.join(pylons, unit)
    parts.append(s3d.material(pylons, *ORANGE))

    return s3d.assembly("sf_landing_pad", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/sf_landing_pad.glb")
