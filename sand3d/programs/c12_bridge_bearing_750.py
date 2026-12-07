"""750 mm elastomeric bridge bearing with separate steel base and top plates."""
from c12_bridge_common import bearing

def build():
    return bearing()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_bridge_bearing_750.glb")
