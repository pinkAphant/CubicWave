"""C12 3 x 3 m court strip with clipped, non-colliding paint inlays."""
import sand3d as s3d
from court_kit import build_strip, court_meta

PIECE_META = court_meta("court_strip_3x3", "C12", "c12.cell", tileMm=[3000, 3000], slabTopMm=120, paintTopMm=122)
PIECE_META["no_collider"] = ["court_paint_0"]


def build(segments=(((-1500, -1475), (1500, -1475)),), name="court_strip_3x3"):
    return build_strip(3000, 3000, segments, name)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/court_strip_3x3.glb")
