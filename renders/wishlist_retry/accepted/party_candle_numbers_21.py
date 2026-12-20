"""Giant gold glitter '21' cake candles on white picks."""
import sand3d as s3d

BRASS = ("brass", "#e5c158")
WHITE = ("snow", "#f7f7f2")
FLAME = ("light", "#ffb84d")


def build():
    parts = []
    with s3d.facets(8):
        for i, cx in enumerate((-42, 42)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"white_pick_{i}", 10, 42), *WHITE), x=cx, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"gold_wax_{i}", 24, 48), *BRASS), x=cx, z=42))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lit_wick_{i}", 10, 20), *FLAME), x=cx, z=90))
    return s3d.assembly("party_candle_numbers_21", *parts)
