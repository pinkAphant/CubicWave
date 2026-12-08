"""Solid machined brass faceted geometric prism paperweight with beveled top facets."""
import sand3d as s3d

BRASS = ("brass", "#D6B04A")


def build():
    with s3d.facets(6):
        # Lower hexagonal prism base (z=0..44)
        base = s3d.at(
            s3d.material(s3d.cylinder("prism_base", 74, 44), *BRASS),
            z=0,
        )
        # Upper beveled hexagonal cap (z=44..68)
        cap = s3d.at(
            s3d.material(s3d.cone("prism_cap", 74, 24, d2=42), *BRASS),
            z=44,
        )
    return s3d.assembly("paperweight_prism_brass", base, cap)
