"""Panoramic 6 m × 6 m, three-storey glass-shaft KHR physics elevator."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_elevator_common import build_elevator, joint_names, piece_meta  # noqa: E402

SIZE = 6000
JOINTS = joint_names()
PIECE_META = piece_meta(SIZE)


def build():
    return build_elevator(SIZE, "c12_elevator_6x6")


if __name__ == "__main__":
    from export_khr import export_piece
    import sand3d as s3d

    s3d.empty_scene()
    obj = build()
    s3d.at(obj, z=0)
    export_piece(obj, "delivery/glass-elevator/c12_elevator_6x6.glb", meta=PIECE_META)
