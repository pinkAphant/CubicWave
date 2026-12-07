"""Deterministic meeting-room pack with table, six chairs and display."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_tower_common import meeting

def build():
    return meeting()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_tower_interior_meeting_6x6.glb")
