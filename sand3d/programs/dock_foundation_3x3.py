"""3000 x 3000 mm four-pile underwater dock foundation."""
from dock_common import foundation

PIECE_META = {"colliderMode": "convexHull", "scene_extras": {"placementClass": "c12-hybrid", "structuralPileCount": 4, "embedmentMm": 2000}}

def build():
    return foundation("dock_foundation_3x3", 3000, 3000)

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/dock_foundation_3x3.glb")
