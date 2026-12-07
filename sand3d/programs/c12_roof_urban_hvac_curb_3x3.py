"""Open-centre 3 m HVAC curb; no slab fills the service opening."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_roof_urban_common import hvac_curb


def build():
    return hvac_curb()


if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_roof_urban_hvac_curb_3x3.glb")
