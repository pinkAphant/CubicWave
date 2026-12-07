"""Shared 3 x 6 m crowned vehicle bridge deck with expansion joints."""
from c12_bridge_common import vehicle_deck

PIECE_META = {"colliderMode": "trimesh", "no_collider": ["centerline_dash_0", "centerline_dash_1", "centerline_dash_2"], "scene_extras": {"placementClass": "c12", "roadCenterline": {"axis": "+Y", "crownMm": 400, "halfWidthMm": 1500}}}

def build():
    return vehicle_deck()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_bridge_deck_3x6.glb")
