"""Trio of bleeding white-and-red pillar candles on a steel tray."""
import sand3d as s3d

TRAY = ("steel", "#22252A")
WAX = ("ceramic", "#FAF7F2")
BLOOD = ("plastic", "#B82525")
FLAME = ("light", "#FFB84D")

CANDLES = [
    (-68, 0, 120, 48),
    (0, 12, 160, 52),
    (68, -8, 100, 46),
]


def build():
    parts = []
    with s3d.facets(8):
        tray = s3d.at(s3d.material(s3d.box("tray", 210, 120, 10), *TRAY), z=0)
        parts.append(tray)
        for i, (cx, cy, ch, cd) in enumerate(CANDLES):
            candle = s3d.at(s3d.material(s3d.cylinder(f"candle_{i}", cd, ch), *WAX), x=cx, y=cy, z=10)
            parts.append(candle)
            drip = s3d.at(s3d.material(s3d.cylinder(f"blood_drip_{i}", cd + 8, 18), *BLOOD), x=cx, y=cy, z=ch - 18)
            parts.append(drip)
            flame = s3d.at(s3d.material(s3d.cone(f"flame_{i}", 12, 24, d2=2), *FLAME), x=cx, y=cy, z=ch + 10)
            parts.append(flame)
    return s3d.assembly("hallow_candle_blood_drip_trio", *parts)
