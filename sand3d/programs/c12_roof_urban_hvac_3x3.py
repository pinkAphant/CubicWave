"""Faceted rooftop HVAC unit with twin fan grilles."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_roof_urban_common import hvac


def build():
    return hvac()


if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_roof_urban_hvac_3x3.glb")
