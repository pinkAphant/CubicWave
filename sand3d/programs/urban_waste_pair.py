"""Metric trash/recycling pair with separate bodies, lids, and color labels."""
import sand3d as s3d
from urban_prop_kit import DARK, GREEN, BLUE, WHITE, prop_meta, at_box, assembly

PIECE_META = prop_meta("urban_waste_pair", "sidewalk.waste_station", [1250, 650], [1400, 900, 1200], streams=["waste", "recycling"])
PIECE_META["no_collider"] = ["waste_label", "recycling_label"]


def build():
    parts = []
    for label, x, material in (("waste", -310, GREEN), ("recycling", 310, BLUE)):
        parts.append(s3d.material(at_box(f"{label}_body", 560, 600, 900, x=x, z=0), *material))
        parts.append(s3d.material(at_box(f"{label}_lid", 590, 630, 100, x=x, z=900), *DARK))
        parts.append(s3d.material(at_box(f"{label}_label", 230, 15, 180, x=x, y=-307, z=500), *WHITE))
    return assembly("urban_waste_pair", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/urban_waste_pair.glb")
