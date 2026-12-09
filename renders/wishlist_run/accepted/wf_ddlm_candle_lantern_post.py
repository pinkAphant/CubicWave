"""Wrought-iron street lantern post with marigold wreath."""
import sand3d as s3d

IRON = ("steel", "#22252A")
BRASS = ("brass", "#C99A3B")
GLASS = ("glass", "#FFE296")
MARIGOLD = ("leaf", "#E87A1E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("lantern_base", 420, 60), *IRON))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fluted_pole", 90, 1780), *IRON), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("marigold_collar", 260, 120), *MARIGOLD), z=1180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_glass", 220, 260), *GLASS), z=1680))
        parts.append(s3d.at(s3d.material(s3d.cone("lantern_cap", 300, 160, d2=40), *IRON), z=1940))
    return s3d.assembly("wf_ddlm_candle_lantern_post", *parts)
