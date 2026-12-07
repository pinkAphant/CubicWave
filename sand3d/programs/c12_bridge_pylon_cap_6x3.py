"""Modular pylon cap with three explicit cable or truss mount sockets."""
from c12_bridge_common import pylon_cap

PIECE_META = {"scene_extras": {"mountSockets": ["cable_mount_0", "cable_mount_1", "cable_mount_2"]}}

def build():
    return pylon_cap()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_bridge_pylon_cap_6x3.glb")
