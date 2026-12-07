"""Metric luggage cart with base, handle, wheels and suitcase."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_hotel_common import luggage_cart

def build():
    return luggage_cart()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_hotel_luggage_cart.glb")
