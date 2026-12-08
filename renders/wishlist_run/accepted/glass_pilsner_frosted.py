"""Tall tapered frosted pilsner beer glass with lager and foam head."""
import sand3d as s3d

GLASS = ("glass", "#d6eef4")
LAGER = ("water", "#e8a428")
FOAM = ("foam", "#f6f2e8")


def build():
    with s3d.facets(12):
        # Hollow frosted glass pilsner tumbler (78 mm dia x 218 mm)
        outer = s3d.cone("pilsner_outer", 62, 218, d2=78)
        inner = s3d.at(s3d.cone("pilsner_inner", 50, 206, d2=66), z=12)
        glass = s3d.at(s3d.material(s3d.cut(outer, inner), *GLASS), z=0)

        # Amber lager fill (z=12..168)
        lager = s3d.at(s3d.material(s3d.cylinder("lager_fill", 64, 156), *LAGER), z=12)

        # Thick creamy foam head (z=168..218)
        foam = s3d.at(s3d.material(s3d.cylinder("foam_head", 70, 50), *FOAM), z=168)

    return s3d.assembly("glass_pilsner_frosted", glass, lager, foam)
