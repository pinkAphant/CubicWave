"""C12 3000x3000x750 mm wrap-around outside-corner porch deck bay seated at z=0.

`concrete` (#8f8f8a) corner piers, under-deck `birch` (#e8e4da) lattice panels
along both exposed outer edges (-X and -Y), and mitered 45-degree herringbone
`pine` (#b88c5a) corner deck planking finishing flush at z=750 mm.
"""
import sand3d as s3d

W, D, H = 3000, 3000, 750
RIM_T, RIM_H = 140, 510
DECK_T = 40

CONCRETE = ("concrete", "#8f8f8a")
RIM = ("pine", "#9d7649")
BIRCH = ("birch", "#e8e4da")
DECK = ("pine", "#b88c5a")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "rim_front",
    "mass_kg": {"rim_front": 320.0},
    "root_extras": {"propRole": "porch_deck_corner", "socketType": "tile", "contactDots": []},
}


def lattice_edge(tag, along_x):
    parts = []
    for zc, nm in ((210, "rail_bot"), (640, "rail_top")):
        rail = s3d.box(f"lattice_{tag}_{nm}", 2760 if along_x else 100,
                       100 if along_x else 2400, 60)
        rail = s3d.at(rail, x=0 if along_x else -1450, y=-1450 if along_x else 0, z=zc)
        parts.append(s3d.material(rail, *BIRCH))
    n_slats, c0, pitch = (4, -1090, 727) if along_x else (4, -900, 600)
    for k in range(n_slats):
        c = c0 + pitch * k
        for sgn in (1, -1):
            slat = s3d.box(f"lattice_{tag}_slat_{k}_{'a' if sgn > 0 else 'b'}",
                           30 if along_x else 20, 20 if along_x else 30, 620)
            if along_x:
                slat = s3d.at(slat, x=c - 219 * sgn, y=-1450 + 12 * sgn, z=236, ry=45 * sgn)
            else:
                slat = s3d.at(slat, x=-1450 + 12 * sgn, y=c + 219 * sgn, z=236, rx=45 * sgn)
            parts.append(s3d.material(slat, *BIRCH))
    return parts


_SD = None


def _sdist(p):
    return _SD(p)


def _clip_half(poly, d_edge, keep_above):
    """Clip a 2D polygon by the half-plane _SD(p) >= d_edge (or <= when keep_above=False)."""
    def inside(p):
        return _sdist(p) >= d_edge if keep_above else _sdist(p) <= d_edge
    out = []
    n = len(poly)
    for i in range(n):
        a, b = poly[i - 1], poly[i]
        ia, ib = inside(a), inside(b)
        if ia != ib:
            da, db = _sdist(a), _sdist(b)
            t = (d_edge - da) / (db - da)
            out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
        if ib:
            out.append(b)
    return out


def herringbone(tag, diag, x_lo, x_hi):
    """45-degree herringbone planks clipped to one half of the corner zone."""
    global _SD
    y_lo, y_hi = -1500, -500
    rect = [(x_lo, y_lo), (x_hi, y_lo), (x_hi, y_hi), (x_lo, y_hi)]
    planks = []
    if diag == "xw":   # planks along (1,1): strip coordinate x - y
        _SD = lambda p: p[0] - p[1]
        d_lo, d_hi = x_lo - y_hi, x_hi - y_lo
    else:              # planks along (1,-1): strip coordinate x + y
        _SD = lambda p: p[0] + p[1]
        d_lo, d_hi = x_lo + y_lo, x_hi + y_hi
    half_w = 93 * 1.4143   # 186 mm plank width measured along the strip coordinate
    k = 0
    d = d_lo + 40
    while d + half_w < d_hi - 20:
        poly = _clip_half(rect, d - half_w, True)
        poly = _clip_half(poly, d + half_w, False)
        if len(poly) >= 3:
            plank = s3d.extrude(f"hb_{tag}_plank_{k}", s3d.poly([(round(px), round(py)) for px, py in poly]), DECK_T)
            planks.append(s3d.at(plank, z=710))
            k += 1
        d += 300
    return planks


def build():
    parts = []

    # corner piers
    for i, (px, py) in enumerate(((-1350, -1350), (1350, -1350),
                                  (1350, 1350), (-1350, 1350))):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"pier_{i}", 300, 300, 200), x=px, y=py, z=0), *CONCRETE))

    # rim frame, z = 200..710
    parts.append(s3d.material(
        s3d.at(s3d.box("rim_front", W, RIM_T, RIM_H), y=-1330, z=200), *RIM))
    parts.append(s3d.material(
        s3d.at(s3d.box("rim_west", RIM_T, 2620, RIM_H), x=-1330, y=50, z=200), *RIM))
    parts.append(s3d.material(
        s3d.at(s3d.box("rim_back", W, RIM_T, RIM_H), y=1430, z=200), *RIM))
    parts.append(s3d.material(
        s3d.at(s3d.box("rim_east", RIM_T, 2520, RIM_H), x=1330, y=0, z=200), *RIM))

    # lattice skirts on the two exposed outer edges
    parts += lattice_edge("front", along_x=True)
    parts += lattice_edge("west", along_x=False)

    # straight field planking
    for k in range(10):    # y in [-500, 1500]
        parts.append(s3d.material(
            s3d.at(s3d.box(f"deck_plank_n_{k}", W, 186, DECK_T), y=-400 + 200 * k, z=710), *DECK))
    for k in range(5):     # y in [-1500, -500], east of the corner zone
        parts.append(s3d.material(
            s3d.at(s3d.box(f"deck_plank_e_{k}", 2000, 186, DECK_T), x=500, y=-1400 + 200 * k, z=710), *DECK))

    # mitered 45-degree herringbone corner zone (x,y in [-1500,-500])
    hb = herringbone("west", "xw", -1500, -1000) + herringbone("east", "xe", -1000, -500)
    parts.append(s3d.material(s3d.join(hb[0], *hb[1:]), *DECK))

    return s3d.assembly("c12_porch_deck_corner_wrap_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_porch_deck_corner_wrap_3x3.glb")
