"""Timber and stone creek-bank abutment with open bearing shelves."""
from c12_bridge_common import abutment

def build():
    return abutment("c12_bridge_creek_abutment_6x3", timber=True)

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_bridge_creek_abutment_6x3.glb")
