"""Short creek approach: 4500 mm road/sidewalk section, 1500 mm long, flush top."""
from c12_bridge_common import approach

PIECE_META = {"colliderMode": "trimesh", "scene_extras": {"roadTopMm": 400, "sidewalkTopMm": 400, "nominalBankWidthMm": 6000}}

def build():
    return approach("c12_bridge_creek_approach_6x1500", 1500)

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_bridge_creek_approach_6x1500.glb")
