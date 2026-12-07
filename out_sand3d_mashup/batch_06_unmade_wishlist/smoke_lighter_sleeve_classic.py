"""Classic oval disposable lighter nestled in an engraved brass pocket sleeve (28x16x82 mm)."""
import sand3d as s3d

BRASS = ("brass", "#D9AC3C")
PLASTIC = ("plastic", "#D42626")
STEEL = ("chrome", "#D8DEE6")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("brass_sleeve", 28, 16, 56), *BRASS), 4),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("lighter_top", 24, 13, 14), *PLASTIC), 3), z=56),
        s3d.at(s3d.material(s3d.box("wind_hood", 12, 11, 12), *STEEL), x=-4, z=70),
        s3d.at(s3d.material(s3d.box("gas_lever", 10, 8, 4), *PLASTIC), x=6, z=70),
    ]
    return s3d.assembly("smoke_lighter_sleeve_classic", *parts)
