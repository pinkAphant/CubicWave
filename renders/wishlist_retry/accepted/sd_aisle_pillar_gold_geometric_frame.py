"""Open brass 4-post geometric frame overflowing with red roses and greenery."""
import sand3d as s3d

WIDTH = 340
DEPTH = 340
HEIGHT = 960

BRASS = ("brass", "#D4A23E")
ROSE = ("fabric", "#C8223A")
LEAF = ("leaf", "#3E6830")
FOAM = ("foam", "#283228")


def build():
    parts = []
    with s3d.facets(6):
        for x in (-156, 156):
            for y in (-156, 156):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"pillar_{x}_{y}", 28, 840), *BRASS), x=x, y=y, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("lower_frame", 340, 340, 24), *BRASS), z=240))
        parts.append(s3d.at(s3d.material(s3d.box("upper_frame", 340, 340, 24), *BRASS), z=840))
        parts.append(s3d.at(s3d.material(s3d.box("floral_foam_tray", 280, 280, 40), *FOAM), z=864))
        for i, (x, y) in enumerate(((-80, -80), (0, -80), (80, -80), (-80, 0), (80, 0), (-80, 80), (0, 80), (80, 80))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rose_{i}", 52, 56), *ROSE), x=x, y=y, z=904))
        for i, (x, y) in enumerate(((-120, 0), (120, 0), (0, -120), (0, 120))):
            parts.append(s3d.at(s3d.material(s3d.box(f"greenery_{i}", 40, 40, 40), *LEAF), x=x, y=y, z=920))
    return s3d.assembly("sd_aisle_pillar_gold_geometric_frame", *parts)
