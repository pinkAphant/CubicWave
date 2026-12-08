"""Galvanized bucket of 11 striped Roman candle tubes seated at z=0 (340x340x780 mm)."""
import sand3d as s3d

STEEL = ("steel", "#9EA8B2")
SAND = ("sand", "#D8C294")
RED = ("plastic", "#D82228")
WHITE = ("plastic", "#F4F0EA")
BLUE = ("plastic", "#2452B8")


def build():
    with s3d.facets(12):
        pail = s3d.material(s3d.cone("pail", 280, 320, d2=340), *STEEL)
        sand = s3d.at(s3d.material(s3d.cylinder("sand_fill", 300, 20), *SAND), z=290)
    parts = [pail, sand]
    with s3d.facets(6):
        for i in range(11):
            r = 0 if i == 0 else 95
            a = i * 2.4
            x, y = (int(r * 0.866 * a), int(r * a)) if r else (0, 0)
            mat = (RED, WHITE, BLUE)[i % 3]
            tube = s3d.material(s3d.cylinder(f"candle_{i}", 26, 460), *mat)
            parts.append(s3d.at(tube, x=x, y=y, z=320))
    return s3d.assembly("sd_firework_crate_roman_candle_bucket", *parts)
