"""Stone bridge abutment, 6 x 3 m, with open steel bearing shelves."""
from c12_bridge_common import abutment

def build():
    return abutment()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_bridge_abutment_6x3.glb")
