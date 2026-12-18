"""Three staggered cream pillar candles with glowing flames on a rough-edge slate platter."""
import sand3d as s3d

SLATE = ("rock", "#383C42")
CREAM = ("plastic", "#F4EED8")
FLAME = ("light", "#FFAA38")

PLATTER = [
    (-112, -28), (-96, -48), (-52, -56), (0, -56), (52, -56), (96, -48),
    (112, -28), (112, 28), (96, 48), (52, 56), (0, 56), (-52, 56),
    (-96, 48), (-112, 28),
]


def build():
    parts = []
    with s3d.facets(8):
        platter = s3d.extrude("slate_platter", s3d.poly(PLATTER), 14)
        parts.append(s3d.material(platter, *SLATE))

    # (x, y, diameter, height)
    candles = [
        (-62, 0, 42, 118),
        (0, 0, 48, 152),
        (62, 0, 42, 128),
    ]
    for i, (cx, cy, d, h) in enumerate(candles):
        with s3d.facets(8):
            wax = s3d.cylinder(f"pillar_candle_{i}", d, h)
            parts.append(s3d.at(s3d.material(wax, *CREAM), x=cx, y=cy, z=14))

        flame = s3d.cone(f"candle_flame_{i}", 12, 16, d2=0)
        parts.append(s3d.at(s3d.material(flame, *FLAME), x=cx, y=cy, z=14 + h))

    return s3d.assembly("pillar_candle_trio_slate", *parts)
