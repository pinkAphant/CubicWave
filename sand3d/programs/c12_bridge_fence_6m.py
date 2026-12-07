"""Continuous 6 m outer bridge fence; three rails and regularly spaced posts."""
from c12_bridge_common import fence

def build():
    return fence()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_bridge_fence_6m.glb")
