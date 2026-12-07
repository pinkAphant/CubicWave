"""C12 freestanding 3 m bleacher support frame, with feet and cross beams."""
import sand3d as s3d
from c12_bleacher_kit import meta, straight_frame

PIECE_META = meta(role="support-frame", groundedFeet=True)


def build():
    return s3d.assembly("c12_bleacher_frame_3x3", straight_frame())


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_bleacher_frame_3x3.glb")
