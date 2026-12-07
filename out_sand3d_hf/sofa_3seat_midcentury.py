"""Mid-century 3-seat sofa 2160x880x820mm.

Front at -Y, z=0. Exposed walnut perimeter plinth rail (2100x820x70 at
z=150..220), four angled splay walnut legs (d=48, facets 8), slim sloped
armrests (z=220..660, velvet #2E6B5E), seat deck slab, long chamfered bench
cushion (seat top z=416, velvet #357A6B), and three angled back cushions
with button-tuft detail.
"""
import sand3d as s3d

WALNUT = ("walnut", "#5C3A21")
VELVET = ("velvet", "#2E6B5E")
VELVET_LT = ("velvet", "#357A6B")


def build():
    parts = []
    # four angled splay walnut legs d=48 h=200 (tilted 3 deg, embed plinth)
    for i, (lx, ly) in enumerate(((-1000, -360), (1000, -360),
                                  (-1000, 360), (1000, 360))):
        with s3d.facets(8):
            leg = s3d.material(
                s3d.at(s3d.cylinder("splay_leg_%d" % i, 48, 200), z=0),
                *WALNUT)
            leg = s3d.at(leg, x=lx, y=ly, rx=2.5 if ly < 0 else -2.5,
                         ry=-2.5 if lx < 0 else 2.5)
            parts.append(leg)
    # exposed walnut perimeter plinth rail 2100x820x70 at z=150..220
    parts.append(s3d.material(
        s3d.at(s3d.box("plinth_rail", 2100, 820, 70), z=150), *WALNUT))
    # slim sloped armrests 120x880x440 at z=220..660
    for i, sx in enumerate((-1020, 1020)):
        parts.append(s3d.material(
            s3d.at(s3d.wedge("armrest_%d" % i, 120, 880, 440, top=90),
                   x=sx, z=220), *VELVET))
    # seat deck slab 1900x680x40 at z=216..256
    parts.append(s3d.material(
        s3d.at(s3d.box("seat_deck_slab", 1900, 680, 40), y=-60, z=216),
        *WALNUT))
    # single long chamfered bench cushion 1900x680x160 at z=256..416
    with s3d.facets(8):
        parts.append(s3d.material(
            s3d.chamfer(
                s3d.at(s3d.box("bench_cushion", 1900, 680, 160), y=-60, z=256),
                25), *VELVET_LT))
    # three back cushions 620x140x404 at z=416..820 with tuft buttons
    for i, bx in enumerate((-620, 0, 620)):
        with s3d.facets(8):
            cushion = s3d.material(
                s3d.chamfer(
                    s3d.at(s3d.box("tuft_back_cushion_%d" % i, 620, 140, 404),
                           x=bx, y=300, z=412), 20),
                *VELVET_LT)
        for j, (tx, tz) in enumerate(((-160, 120), (0, 120), (160, 120),
                                      (-160, 270), (0, 270), (160, 270))):
            with s3d.facets(8):
                btn = s3d.at(s3d.cylinder("tuft_button_%d_%d" % (i, j), 30, 16),
                             x=bx + tx, y=233, z=416 + tz)
                btn = s3d.material(btn, *VELVET)
            parts.append(btn)
        parts.append(cushion)
    return s3d.assembly("sofa_3seat_midcentury", *parts)
