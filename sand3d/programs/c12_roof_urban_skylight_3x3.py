"""Three-metre skylight with physical glazing and open curb below."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_roof_urban_common import skylight


def build():
    return skylight()


if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_roof_urban_skylight_3x3.glb")
