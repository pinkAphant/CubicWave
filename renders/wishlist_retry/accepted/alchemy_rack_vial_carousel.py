"""Rotating brass vial carousel with sixteen stoppered glass vials."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
BRASS = ("brass", "#D8A84E")
GLASS = ("glass", "#D8F4FF")


def build():
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("carousel_oak_base", 420, 48), *OAK), z=0)
        spindle = s3d.at(s3d.material(s3d.cylinder("carousel_brass_spindle", 36, 540), *BRASS), z=48)
        finial = s3d.at(s3d.material(s3d.sphere("carousel_finial", 60), *BRASS), z=560)
        parts = [base, spindle, finial]
        for tier, z in enumerate((120, 350)):
            disc = s3d.at(s3d.material(s3d.cylinder(f"carousel_disc_{tier}", 420, 24), *BRASS), z=z)
            parts.append(disc)
            for i in range(8):
                import math
                a = math.radians(i * 45)
                x, y = round(150 * math.cos(a)), round(150 * math.sin(a))
                vial = s3d.at(s3d.material(s3d.cylinder(f"carousel_vial_{tier}_{i}", 44, 150), *GLASS), x=x, y=y, z=z + 24)
                parts.append(vial)
    return s3d.assembly("alchemy_rack_vial_carousel", *parts)
