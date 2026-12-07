"""Exposed inner-perimeter chord rail for the R=3000 mm, 30-degree wedge."""
import sand3d as s3d
from c12_bleacher_kit import build_sector_rail, meta

PIECE_META = meta(role="exposed-inner-perimeter-rail", radiusMm=3000, wedgeDegrees=30, heightMm=1100)


def build():
    return build_sector_rail(3000, 4500, "c12_bleacher_rail_wedge_inner_30")


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_bleacher_rail_wedge_inner_30.glb")
