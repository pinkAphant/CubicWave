"""Giant gold glitter numeral '21' cake candles with white picks and lit wicks."""
import sand3d as s3d

BRASS = ("brass", "#e5c158")
WHITE = ("snow", "#f7f5ef")
FLAME = ("light", "#ffb84d")


def _numeral_2(name, x):
    # Sculpted blocky numeral '2' in the XZ plane, 42 x 12 x 92 mm
    segs = [
        ("top", 0, 82, 42, 10),
        ("ur", 16, 46, 10, 40),
        ("mid", 0, 41, 42, 10),
        ("ll", -16, 26, 10, 24),
        ("bot", 0, 0, 42, 10),
    ]
    parts = []
    for tag, sx, sz, w, h in segs:
        b = s3d.box(f"{name}_{tag}", w, 12, h)
        b = s3d.at(b, x=x + sx, z=18 + sz)
        parts.append(s3d.material(b, *BRASS))
    return parts


def _numeral_1(name, x):
    # Sculpted blocky numeral '1' in the XZ plane, 42 x 12 x 92 mm
    segs = [
        ("stem", 6, 0, 14, 92),
        ("flag", -8, 74, 16, 18),
        ("foot", 0, 0, 42, 10),
    ]
    parts = []
    for tag, sx, sz, w, h in segs:
        b = s3d.box(f"{name}_{tag}", w, 12, h)
        b = s3d.at(b, x=x + sx, z=18 + sz)
        parts.append(s3d.material(b, *BRASS))
    return parts


def build():
    parts = []
    with s3d.facets(8):
        for tag, x in (("two", -35), ("one", 35)):
            parts += _numeral_2(f"candle_{tag}", x) if tag == "two" else _numeral_1(f"candle_{tag}", x)
            pick = s3d.cylinder(f"pick_{tag}", 6, 20)
            pick = s3d.at(pick, x=x, z=0)
            parts.append(s3d.material(pick, *WHITE))
            wick = s3d.cylinder(f"wick_{tag}", 8, 10)
            wick = s3d.at(wick, x=x, z=100)
            parts.append(s3d.material(wick, *FLAME))
    return s3d.assembly("party_candle_numbers_21", *parts)
