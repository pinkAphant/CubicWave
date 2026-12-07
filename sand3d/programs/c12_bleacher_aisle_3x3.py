"""C12 3 m stepped bleacher aisle: six 500 x 225 mm rises, no seats."""
import sand3d as s3d
from c12_bleacher_kit import build_straight, meta

PIECE_META = meta(circulation="stepped-aisle", clearWidthMm=3000, seatCollidersInAisle=0)


def build():
    return build_straight("aisle", "c12_bleacher_aisle_3x3")


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_bleacher_aisle_3x3.glb")
