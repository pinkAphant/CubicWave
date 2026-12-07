"""Separate flush 750 x 6000 mm bridge sidewalk with a segmented inner curb."""
from c12_bridge_common import sidewalk

PIECE_META = {"colliderMode": "trimesh", "scene_extras": {"walkingTopMm": 400, "curbFreeEndMm": 600}}

def build():
    return sidewalk()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_bridge_sidewalk_750x6000.glb")
