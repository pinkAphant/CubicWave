"""Stackable 3 x 3 x 3 m bridge pier segment with steel stack collars."""
from c12_bridge_common import pier_segment

def build():
    return pier_segment()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_bridge_pier_3x3.glb")
