"""Tall tapered glass pilsner beer glass filled with lager and foam head."""
import sand3d as s3d

GLASS = ("glass", "#d6eef4")
LAGER = ("water", "#e8a428")
FOAM = ("foam", "#f6f2e8")


def build():
    with s3d.facets(12):
        # Hollowed tapered glass tumbler (78 mm dia at z=0..200)
        tumbler = s3d.at(s3d.cone("pilsner_tumbler", 78, 200, d2=64), z=0)
        cavity = s3d.at(s3d.cone("pilsner_cavity", 64, 184, d2=52), z=12)
        tumbler = s3d.cut(tumbler, cavity)

        # Amber lager liquid fill (z=12..176)
        lager = s3d.at(s3d.cone("lager_liquid", 62, 164, d2=54), z=12)

        # Thick creamy foam head (z=176..218)
        foam = s3d.at(s3d.cone("foam_head", 56, 42, d2=62), z=176)

    return s3d.assembly("glass_pilsner_frosted", tumbler, lager, foam)
