"""Flush 750 x 1500 mm foot-traffic transition with tapering curb only."""
from c12_bridge_common import curb_transition

def build():
    return curb_transition()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_bridge_curb_transition_750x1500.glb")
