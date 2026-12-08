"""Artisan `copper` (#c47842) two-piece French cocktail shaker seated at z=0 with domed press-fit cap and seamless waist."""
import sand3d as s3d

COPPER = ("copper", "#C47842")


def build():
    with s3d.facets(12):
        tin_base = s3d.at(
            s3d.material(s3d.cone("french_tin_base", 82, 148, d2=90), *COPPER),
            z=0,
        )
        tin_cap = s3d.at(
            s3d.material(s3d.cone("french_tin_cap", 90, 80, d2=24), *COPPER),
            z=148,
        )
        finial = s3d.at(
            s3d.material(s3d.sphere("copper_finial", 24), *COPPER),
            z=204,
        )

    return s3d.assembly("shaker_french_copper", tin_base, tin_cap, finial)
