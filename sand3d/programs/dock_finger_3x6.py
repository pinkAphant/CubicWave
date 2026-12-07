"""Complete four-pile 3 x 6 m finger dock; open both long sides for boats."""
from dock_common import complete_bay

PIECE_META = {"colliderMode": "convexHull", "scene_extras": {"placementClass": "c12-hybrid", "structuralPileCount": 4, "boatClearanceBothSides": True}}

def build():
    return complete_bay("dock_finger_3x6", 3000, 6000)

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/dock_finger_3x6.glb")
