"""C12 straight 3 m bleacher bay with fifteen individual seats."""
import sand3d as s3d
from c12_bleacher_kit import build_straight, meta

PIECE_META = meta(seatingVariant="individual-seat", seatingRows=3, seatsPerRow=5)


def build():
    return build_straight("seat", "c12_bleacher_seat_3x3")


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_bleacher_seat_3x3.glb")
