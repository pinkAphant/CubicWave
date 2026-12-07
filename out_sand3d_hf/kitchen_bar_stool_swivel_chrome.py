"""Swivel chrome-and-leather counter bar stool with backrest 440x460x920mm, floor z=0."""
import sand3d as s3d

CHROME = ("chrome", "#D0D7DE")
LEATHER = ("leather", "#8E3A32")


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def build():
    p = []
    with s3d.facets(14):
        base = s3d.material(s3d.cylinder("trumpet_base", 410, 35), *CHROME)
        p.append(s3d.at(base, z=0))
        column = s3d.material(s3d.cylinder("chrome_column", 56, 525), *CHROME)
        p.append(s3d.at(column, z=35))
        # circular footrest ring at z=250 tied to the column by a spoke
        import math as _m
        pts = [(round(110 * _m.cos(_m.radians(a)), 1),
                round(110 * _m.sin(_m.radians(a)), 1), 250)
               for a in range(0, 361, 30)]
        ring = s3d.wire("footrest_ring", pts, 20)
        p.append(s3d.material(ring, *CHROME))
        spoke = s3d.wire("footrest_spoke", [(0, -15, 250), (0, -100, 250)], 20)
        p.append(s3d.material(spoke, *CHROME))
    # rotating leather seat + low wrap backrest assembly
    seat_parts = []
    cushion = _b("seat_cushion", 400, 460, 90, LEATHER, z=560)
    s3d.chamfer(cushion, 18, edges="all")
    seat_parts.append(cushion)
    seat_parts.append(_b("backrest_main", 440, 70, 270, LEATHER, y=155, z=650))
    for sx, tag in ((-1, "l"), (1, "r")):
        seat_parts.append(_b(f"backrest_wing_{tag}", 70, 200, 200, LEATHER,
                             x=sx * 182, y=86, z=650))
    seat = s3d.group("seat_swivel_group", *seat_parts)
    s3d.joint("seat_swivel", seat, on=s3d.bbox(p[1], "+Z"),
              kind="revolute", axis="Z", range=(-180, 180))
    return s3d.assembly("kitchen_bar_stool_swivel_chrome", *p, seat)
