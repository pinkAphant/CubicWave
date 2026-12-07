"""C12 3 m exposed-edge guardrail; place only on an exposed perimeter."""
import sand3d as s3d
from c12_bleacher_kit import build_rail, meta

PIECE_META = meta(role="exposed-edge-rail", lengthMm=3000, heightMm=1100)


def build():
    return build_rail()


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_bleacher_rail_3m.glb")
