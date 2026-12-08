"""Pair of oversized polka-dot Easter eggs on a moss turf plinth (880x520x740 mm)."""
import sand3d as s3d

MOSS = ("moss", "#5A8A3C")
LAVENDER = ("glossy_plastic", "#C8A8F4")
MINT = ("glossy_plastic", "#A8E898")
DOT = ("painted_metal", "#FFFFFF")


def build():
    parts = []
    with s3d.facets(12):
        plinth = s3d.cylinder("turf_plinth", 520, 60)
        parts.append(s3d.material(plinth, *MOSS))
        tall = s3d.at(s3d.sphere("lavender_egg", 420), x=-140, z=60)
        parts.append(s3d.material(tall, *LAVENDER))
        small = s3d.at(s3d.sphere("mint_egg", 300), x=220, z=60)
        parts.append(s3d.material(small, *MINT))
        for i, (dx, dz) in enumerate(((-220, 220), (-60, 300), (-140, 120))):
            dot = s3d.at(s3d.cylinder(f"lavender_dot_{i}", 70, 14), x=dx, y=-195, z=dz, rx=90)
            parts.append(s3d.material(dot, *DOT))
        for i, (dx, dz) in enumerate(((160, 160), (280, 200))):
            dot = s3d.at(s3d.cylinder(f"mint_dot_{i}", 56, 14), x=dx, y=-140, z=dz, rx=90)
            parts.append(s3d.material(dot, *DOT))
    return s3d.assembly("sd_giant_easter_egg_polka_dot_pair", *parts)
