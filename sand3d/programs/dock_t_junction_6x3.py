"""Complete four-pile 6 x 3 m rectangular T-junction dock module."""
from dock_common import complete_bay

PIECE_META = {"colliderMode": "convexHull", "scene_extras": {"placementClass": "c12-hybrid", "structuralPileCount": 4, "junction": "T"}}

def build():
    return complete_bay("dock_t_junction_6x3", 6000, 3000)

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/dock_t_junction_6x3.glb")
