"""Complete four-pile 3 x 3 m end dock with a resilient end bumper."""
from dock_common import complete_bay

PIECE_META = {"colliderMode": "convexHull", "scene_extras": {"placementClass": "c12-hybrid", "structuralPileCount": 4}}

def build():
    return complete_bay("dock_end_3x3", 3000, 3000, bumper_end=True)

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/dock_end_3x3.glb")
