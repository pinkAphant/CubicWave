"""Metric 900 mm steel bollard with reflective band and anchored foot."""
import sand3d as s3d
from urban_prop_kit import STEEL, WHITE, prop_meta, at_box, at_cylinder, assembly

PIECE_META = prop_meta("urban_bollard", "sidewalk.bollard_anchor", [260, 260], [300, 300, 950], heightMm=900)


def build():
    foot = s3d.material(at_box("bollard_foot", 260, 260, 30), *STEEL)
    post = s3d.material(at_cylinder("bollard_post", 160, 870, z=30), *STEEL)
    band = s3d.material(at_cylinder("bollard_reflective_band", 166, 90, z=650), *WHITE)
    return assembly("urban_bollard", foot, post, band)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/urban_bollard.glb")
