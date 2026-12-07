"""Deterministic six-desk open-office furniture and lighting pack."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_tower_common import open_office

def build():
    return open_office()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_tower_interior_open_office_6x6.glb")
