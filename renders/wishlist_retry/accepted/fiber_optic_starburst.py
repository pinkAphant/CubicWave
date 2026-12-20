"""Retro fiber-optic starburst table lamp with chrome cone base and radiating optical rods."""
import math
import sand3d as s3d

CHROME = ("chrome", "#C8CFD6")
MINT = ("light", "#66FFCC")
PINK = ("light", "#FF66CC")


def build():
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cone("chrome_cone_base", 108, 64, d2=28), *CHROME), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("center_stem", 12, 256), *CHROME), z=64)
        crown = s3d.at(s3d.material(s3d.sphere("crown_hub", 24), *CHROME), z=308)

    parts = [base, stem, crown]
    for i in range(8):
        ang = i * 45
        rad = math.radians(ang)
        mat = MINT if i % 2 == 0 else PINK
        with s3d.facets(4):
            rod = s3d.at(
                s3d.material(s3d.cylinder(f"fiber_rod_{i}", 10, 120), *mat),
                x=round(42 * math.cos(rad)),
                y=round(42 * math.sin(rad)),
                z=200,
                rx=round(32 * math.sin(rad)),
                ry=round(-32 * math.cos(rad)),
            )
        parts.append(rod)

    return s3d.assembly("fiber_optic_starburst", *parts)
