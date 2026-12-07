"""Three-piece stainless-steel cobbler cocktail shaker with strainer shoulder and cap (90x90x235 mm)."""
import sand3d as s3d

STEEL = ("chrome", "#DCE2E8")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("shaker_tin", 64, 155, 88), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cone("strainer_dome", 88, 46, 38), *STEEL), z=155))
        parts.append(s3d.at(s3d.material(s3d.cone("jigger_cap", 38, 34, 34), *STEEL), z=201))
    return s3d.assembly("lounge_cocktail_shaker_cobbler", *parts)
