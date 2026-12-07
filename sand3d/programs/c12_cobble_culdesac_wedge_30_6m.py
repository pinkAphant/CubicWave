"""Exact 30-degree cobble turnaround sector with a granite outer curb."""
import math
import sand3d as s3d
from c12_rambler_common import box

ROAD = ("rock", "#706d67")
CURB = ("rock", "#949088")
MORTAR = ("concrete", "#585754")
PIECE_META = {"colliderMode": "trimesh"}
HALF_CHORD = 3000 * math.sqrt(2 - math.sqrt(3))


def build():
    sector = s3d.poly([(0, 0), (-HALF_CHORD, 6000), (HALF_CHORD, 6000)])
    parts = [s3d.material(s3d.extrude("mortar_bed", sector, 100), *MORTAR),
             box("outer_granite_curb", 3120, 500, 50, CURB, y=5750, z=100)]
    for i in range(1, 12):
        y = i * 500
        half = HALF_CHORD * y / 6000
        points = [(-half, y - 20), (half, y - 20), (half, y + 20), (-half, y + 20)]
        band = s3d.material(s3d.extrude("concentric_cobble_band", s3d.poly(points), 20), *ROAD)
        parts.append(s3d.at(band, z=80))
    return s3d.assembly("c12_cobble_culdesac_wedge_30_6m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_culdesac_wedge_30_6m.glb")
