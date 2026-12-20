"""Two-piece Boston cocktail shaker seated at z=0 with weighted `brushed_steel` (#808890) bottom tin and nested `glass` (#d8eef4) mixing pint."""
import sand3d as s3d

STEEL = ("brushed_steel", "#808890")
GLASS = ("glass", "#D8EEF4")


def build():
    with s3d.facets(12):
        tin = s3d.at(s3d.material(s3d.cone("boston_tin", 82, 112, 94), *STEEL), z=0)
        pint = s3d.at(s3d.material(s3d.cone("mixing_pint", 74, 142, 86), *GLASS), z=112)
    return s3d.assembly("shaker_boston_tin", tin, pint)
