"""Galvanized pail of 11 striped Roman candle tubes."""
import sand3d as s3d

STEEL = ("steel", "#9EA8B2")
SAND = ("sand", "#D8C294")
RED = ("plastic", "#D82228")
WHITE = ("plastic", "#F4F0EA")
BLUE = ("plastic", "#2452B8")


def build():
    with s3d.facets(12):
        pail = s3d.material(s3d.cone("galvanized_pail", 280, 260, d2=340), *STEEL)
        sand = s3d.at(s3d.material(s3d.cylinder("sand_fill", 310, 30), *SAND), z=220)
    parts = [pail, sand]
    for i in range(11):
        mat = (RED, WHITE, BLUE)[i % 3]
        with s3d.facets(6):
            tube = s3d.material(s3d.cylinder(f"roman_candle_{i}", 24, 520), *mat)
        parts.append(s3d.at(tube, x=(i % 4 - 1.5) * 42, y=(i // 4 - 1) * 42, z=250))
    return s3d.assembly("sd_firework_crate_roman_candle_bucket", *parts)
