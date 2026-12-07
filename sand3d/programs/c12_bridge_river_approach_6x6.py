"""Six-metre river approach with shared crown and flush pedestrian surfaces."""
from c12_bridge_common import approach

PIECE_META = {"colliderMode": "trimesh", "scene_extras": {"roadTopMm": 400, "sidewalkTopMm": 400, "nominalBankWidthMm": 6000}}

def build():
    return approach("c12_bridge_river_approach_6x6", 6000)

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_bridge_river_approach_6x6.glb")
