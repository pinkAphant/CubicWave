"""Stackable 3 x 3 x 3 m modular bridge pylon leg."""
from c12_bridge_common import pylon_leg

def build():
    return pylon_leg()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_bridge_pylon_leg_3x3.glb")
