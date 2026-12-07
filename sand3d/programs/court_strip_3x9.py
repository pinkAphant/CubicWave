"""C12 3 x 9 m court strip for long sidelines and lane rectangles."""
import sand3d as s3d
from court_kit import build_strip, court_meta

PIECE_META = court_meta("court_strip_3x9", "C12", "c12.cell", tileMm=[3000, 9000], slabTopMm=120, paintTopMm=122)
PIECE_META["no_collider"] = ["court_paint_0"]


def build(segments=(((-1475, -4500), (-1475, 4500)),), name="court_strip_3x9"):
    return build_strip(3000, 9000, segments, name)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/court_strip_3x9.glb")
