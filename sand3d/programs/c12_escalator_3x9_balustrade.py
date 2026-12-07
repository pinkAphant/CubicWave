"""Twin glass balustrade and handrail variant for the exact C12 escalator."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_escalator_3x9 import VARIANT_PIECE_META, build_balustrade  # noqa: E402

PIECE_META = VARIANT_PIECE_META


def build():
    return build_balustrade()


if __name__ == "__main__":
    from export_khr import export_piece
    import sand3d as s3d

    s3d.empty_scene()
    obj = build()
    s3d.at(obj, z=0)
    export_piece(obj, "delivery/escalator/c12_escalator_3x9_balustrade.glb", meta=PIECE_META)
