"""Composed 48 m twin-bascule crossing for WO-C12-019.

Every 6 m span, sidewalk, fence, pier, pylon course, leaf, rest, and toll asset
remains an instance of its bounded module. No huge-bridge mesh is authored here.
"""
import sand3d as s3d
from c12_bridge_common import vehicle_deck, sidewalk, fence, pile_cap, pier_segment, pylon_brace, pylon_cap
from c12_bridge_river_approach_6x6 import build as approach
from c12_drawbridge_leaf_3x6 import build as leaf
from c12_drawbridge_locking_rest import build as locking_rest
from c12_drawbridge_pylon_sheave import build as sheave
from c12_toll_booth_3x3 import build as booth
from c12_toll_lane_barrier_6m import build as barrier


def put(obj, x=0, y=0, z=0, rz=0):
    s3d.at(obj, x=x, y=y, z=z, rz=rz)
    return obj


def fixed_span(parts, centre):
    parts.append(put(vehicle_deck(), y=centre))
    fence_x = 2500 if abs(centre) == 9010 else 2300
    for sx, side in ((-1, "left"), (1, "right")):
        parts.append(put(sidewalk(f"fixed_walk_{side}_{centre}"), x=sx * 1875, y=centre, rz=180 if sx < 0 else 0))
        parts.append(put(fence(f"fixed_fence_{side}_{centre}"), x=sx * fence_x, y=centre, z=400))


def build():
    parts = []
    for centre in (-15000, -9010, 9010, 15000):
        fixed_span(parts, centre)
    parts.append(put(approach(), y=-21000))
    parts.append(put(approach(), y=21000, rz=180))
    parts.append(put(leaf(), y=-3500, z=0))
    parts.append(put(leaf(), y=3500, z=0, rz=180))
    parts.append(put(locking_rest(), x=-1000, z=-680))
    parts.append(put(locking_rest(), x=1000, z=-680, rz=180))

    # Four independent support stations; stacked courses stay separately instanced.
    for y in (-12000, -6000, 6000, 12000):
        parts.append(put(pile_cap(), y=y, z=-600))
        parts.append(put(pier_segment(), y=y, z=-3600))
        parts.append(put(pier_segment(), y=y, z=-6600))
    for y in (-6000, 6000):
        for level in (0, 3000, 6000):
            parts.append(put(pylon_brace(), y=y, z=level))
        parts.append(put(pylon_cap(), y=y, z=9000))
        parts.append(put(sheave(), y=y, z=9800))

    parts.append(put(booth(), x=-3750, y=-21000, z=200, rz=180))
    parts.append(put(barrier(), y=-18000, z=400))
    return s3d.assembly("c12_drawbridge_crossing", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_drawbridge_crossing.glb")
