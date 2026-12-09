"""Romantic snow globe with couple under red umbrella (125x125x165 mm)."""
import sand3d as s3d

CERAMIC = ("ceramic", "#f472b6")
GLASS = ("glass", "#e6f4f8")
BENCH = ("painted_metal", "#1e2226")
FIG1 = ("painted_metal", "#3b82f6")
FIG2 = ("painted_metal", "#facc15")
UMBRELLA = ("velvet", "#dc2626")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ceramic_base", 125, 42), *CERAMIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("glass_dome", 120), *GLASS), z=42))
    parts.append(s3d.at(s3d.material(s3d.box("mini_bench", 56, 22, 10), *BENCH), z=42))
    parts.append(s3d.at(s3d.material(s3d.box("figure_1", 20, 18, 42), *FIG1), x=-14, z=52))
    parts.append(s3d.at(s3d.material(s3d.box("figure_2", 20, 18, 40), *FIG2), x=14, z=52))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("umbrella_canopy", 76, 26, d2=8), *UMBRELLA), z=110))
    return s3d.assembly("val_snow_globe_couple_umbrella", *parts)
