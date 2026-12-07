"""C12 straight 3 m bleacher bay with three bench rows."""
import sand3d as s3d
from c12_bleacher_kit import build_straight, meta

PIECE_META = meta(seatingVariant="bench", seatingRows=3)


def build():
    return build_straight("bench", "c12_bleacher_bench_3x3")


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_bleacher_bench_3x3.glb")
