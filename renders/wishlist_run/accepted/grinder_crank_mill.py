"""Top-crank brushed_steel herb mill grinder seated at z=0 with folding chrome hand crank and side drawer tray."""
import sand3d as s3d

STEEL = ("brushed_steel", "#788088")
CHROME = ("chrome", "#C4CCD4")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drawer_tray", 68, 14), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lower_chamber", 64, 28), *STEEL), z=14))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mid_ring", 66, 8), *BRASS), z=42))
        parts.append(s3d.at(s3d.material(s3d.cylinder("upper_chamber", 64, 24), *STEEL), z=50))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_cap", 68, 10), *STEEL), z=74))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crank_stem", 10, 16), *CHROME), z=84))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crank_knob", 16, 14), *CHROME), x=18, z=92))
    return s3d.assembly("grinder_crank_mill", *parts)
