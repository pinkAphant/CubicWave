"""Two-car four-section glazed overhead garage wall."""
import sand3d as s3d
from c12_rambler_garage_common import build_garage, META_DOUBLE
PIECE_META = META_DOUBLE

def build():
    return build_garage("c12_rambler_garage_door_double_6x3", True)

if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_garage_door_double_6x3.glb")
