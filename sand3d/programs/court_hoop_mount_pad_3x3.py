"""C12-hybrid 3 x 3 m hoop pad: C12 slab plus typed metric-prop anchors."""
import sand3d as s3d
from court_kit import build_strip, court_meta

PIECE_META = court_meta(
    "court_hoop_mount_pad_3x3", "C12-hybrid", "c12.cell+metric.hoop",
    tileMm=[3000, 3000], slabTopMm=120,
    metricMount={"asset": "court_basketball_hoop", "originMm": [0, 400, 120], "rimCenterHeightAbovePlayingSurfaceMm": 3050},
    anchorPatternMm=[[-350, 250], [350, 250], [-350, 850], [350, 850]],
)
PIECE_META["no_collider"] = [f"hoop_anchor_bolt_{i}" for i in range(4)]


def build():
    return build_strip(3000, 3000, (), "court_hoop_mount_pad_3x3", pad=True)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/court_hoop_mount_pad_3x3.glb")
