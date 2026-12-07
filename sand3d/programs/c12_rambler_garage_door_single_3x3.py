"""Single-car four-section glazed overhead garage wall."""
import sand3d as s3d
from c12_rambler_garage_common import build_garage, META_SINGLE
PIECE_META = META_SINGLE

def build():
    return build_garage("c12_rambler_garage_door_single_3x3", False)

if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_garage_door_single_3x3.glb")
