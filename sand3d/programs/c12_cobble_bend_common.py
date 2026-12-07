"""Faceted annular cobble bends fitted to exact rectangular C12 envelopes."""
import math
import sand3d as s3d

MORTAR = ("concrete", "#585754")
ROCK = ("rock", "#706d67")
ROCK_ALT = ("rock", "#615e59")
GUTTER = ("rock", "#89857d")
PIECE_META = {"colliderMode": "trimesh"}


def build_bend(name, width, depth, degrees):
    segments = max(3, round(degrees / 10))
    inner, outer = 3000.0, 3000.0 + (3000 if width == 3000 else 6000)
    angles = [math.radians(-degrees / 2 + degrees * i / segments) for i in range(segments + 1)]

    def point(r, a):
        return (r * math.sin(a), r * math.cos(a))

    raw = [point(r, a) for r in (inner, outer) for a in angles]
    xmin, xmax = min(p[0] for p in raw), max(p[0] for p in raw)
    ymin, ymax = min(p[1] for p in raw), max(p[1] for p in raw)

    def fit(p):
        return ((p[0] - (xmin + xmax) / 2) * width / (xmax - xmin),
                (p[1] - (ymin + ymax) / 2) * depth / (ymax - ymin))

    def sector(r0, r1, i=0, j=None):
        jj = segments if j is None else j
        points = [point(r0, a) for a in angles[i:jj + 1]]
        points += [point(r1, a) for a in reversed(angles[i:jj + 1])]
        return [fit(p) for p in points]

    parts = [s3d.material(s3d.extrude("mortar_bend_bed", s3d.poly(sector(inner, outer)), 80), *MORTAR)]
    bands = 6 if width == 6000 else 4
    step = (outer - inner) / bands
    for b in range(bands):
        r0 = inner + b * step + 15
        r1 = inner + (b + 1) * step - 15
        band = s3d.material(s3d.extrude(f"radial_sett_band_{b}", s3d.poly(sector(r0, r1)), 20),
                            *(ROCK if b % 2 else ROCK_ALT))
        parts.append(s3d.at(band, z=80))
    for tag, r0, r1 in (("inner", inner, inner + 300), ("outer", outer - 300, outer)):
        gutter = s3d.material(s3d.extrude(f"{tag}_gutter", s3d.poly(sector(r0, r1)), 30), *GUTTER)
        parts.append(s3d.at(gutter, z=70))
    return s3d.assembly(name, *parts)
