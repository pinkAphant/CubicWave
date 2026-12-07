"""Metric 1800 mm courtside bench with three seat slats and backrest."""
import sand3d as s3d
from court_kit import build_bench, court_meta

PIECE_META = court_meta("court_bench", "metric", "court.team_bench", lengthMm=1800, keepClearOfPlayingLines=True)


def build():
    return build_bench()


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/court_bench.glb")
