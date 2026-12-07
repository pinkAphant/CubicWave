"""Roof drain body and removable geometric grate."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_roof_urban_common import drain


def build():
    return drain()


if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_roof_urban_drain.glb")
