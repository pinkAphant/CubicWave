"""C12 stepped 3 m side guardrail following the three bleacher tiers."""
import sand3d as s3d
from c12_bleacher_kit import build_rail, meta

PIECE_META = meta(role="exposed-stepped-side-rail", lengthMm=3000, followsTierElevations=True)


def build():
    return build_rail("c12_bleacher_rail_side_3m", stepped=True)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_bleacher_rail_side_3m.glb")
