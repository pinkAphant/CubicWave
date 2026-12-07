"""6 x 3 m pylon bracing frame; stack with shared pylon legs and caps."""
from c12_bridge_common import pylon_brace

PIECE_META = {"colliderMode": "convexHull"}

def build():
    return pylon_brace()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_bridge_pylon_brace_6x3.glb")
