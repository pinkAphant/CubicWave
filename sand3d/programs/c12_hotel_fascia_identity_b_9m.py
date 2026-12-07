"""Chain identity B: warm terracotta geometric blocks."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_hotel_common import fascia

def build():
    return fascia("b")

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_hotel_fascia_identity_b_9m.glb")
