"""Optional narrow pedestrian-only 1500 x 6000 mm bridge deck."""
import sand3d as s3d
from c12_bridge_common import CONCRETE, STEEL

PIECE_META = {"scene_extras": {"traffic": "pedestrian-only", "walkingTopMm": 300}}

def build():
    slab = s3d.material(s3d.box("foot_deck", 1500, 6000, 300), *CONCRETE)
    mounts = [s3d.material(s3d.at(s3d.box(f"fence_mount_{i}_{j}", 120, 120, 100), x=x, y=y, z=300), *STEEL) for i, x in enumerate((-690, 690)) for j, y in enumerate((-2400, 0, 2400))]
    return s3d.assembly("c12_bridge_foot_deck_1500x6000", slab, *mounts)

if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_bridge_foot_deck_1500x6000.glb")
