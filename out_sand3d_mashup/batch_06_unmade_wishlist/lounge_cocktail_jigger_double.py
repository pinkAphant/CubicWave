"""Hourglass double-sided copper bar jigger with rolled rims (48x48x96 mm)."""
import sand3d as s3d

COPPER = ("copper", "#D97A4A")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("jigger_bot", 42, 42, 16), *COPPER))
        parts.append(s3d.at(s3d.material(s3d.cone("jigger_top", 16, 54, 48), *COPPER), z=42))
    return s3d.assembly("lounge_cocktail_jigger_double", *parts)
