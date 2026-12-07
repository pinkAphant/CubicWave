"""Raised toll island outside the vehicle lane and the barrier sweep."""
import sand3d as s3d
from c12_bridge_common import CONCRETE, PAINT

def build():
    island = s3d.material(s3d.box("toll_island", 1500, 6000, 200), *CONCRETE)
    stripes = [s3d.material(s3d.at(s3d.box(f"island_marker_{i}", 120, 500, 4), x=-650, y=y, z=196), *PAINT) for i, y in enumerate((-2000, 0, 2000))]
    return s3d.assembly("c12_toll_lane_island_1500x6000", island, *stripes)

if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_toll_lane_island_1500x6000.glb")
