"""Floating Wizard Candle Cluster 680x680x1360 mm seated at z=0: marble floor sigil ring with seven staggered hovering wax candles and glowing flames."""
import sand3d as s3d

MARBLE = ("marble", "#323644")
WAX = ("plastic", "#f0ead8")
FLAME = ("light", "#ffaa33")

# (x, y, base_z, height) for seven staggered hovering candles
CANDLES = [
    (0, 0, 760, 340),
    (-190, -110, 520, 280),
    (190, -110, 580, 300),
    (-150, 170, 640, 260),
    (160, 160, 700, 290),
    (-260, 40, 420, 220),
    (260, 30, 460, 240),
]


def build():
    with s3d.facets(8):
        sigil = s3d.at(s3d.material(s3d.cylinder("marble_sigil_ring", 680, 48), *MARBLE), z=0)
        parts = [sigil]
        for i, (cx, cy, bz, ch) in enumerate(CANDLES):
            candle = s3d.at(s3d.material(s3d.cylinder(f"wax_candle_{i}", 72, ch), *WAX), x=cx, y=cy, z=bz)
            flame = s3d.at(s3d.material(s3d.cone(f"candle_flame_{i}", 44, 90, d2=8), *FLAME), x=cx, y=cy, z=bz + ch)
            parts.extend([candle, flame])
    return s3d.assembly("dungeon_light_floating_candles", *parts)
