"""Medium mid-century geometric living-room rug 1800x1200x14mm, floor z=0.

10mm rubber non-slip backing (#2A2C2E) with 8mm edge-to-edge woven fabric
tiles: oatmeal field (#D7CEBF), mustard band (#C99A3B), slate-teal band
(#3B606B), all chamfered 2mm on top.
"""
import sand3d as s3d

OATMEAL = ("fabric", "#D7CEBF")
MUSTARD = ("fabric", "#C99A3B")
SLATE = ("fabric", "#3B606B")
RUBBER = ("rubber", "#2A2C2E")


def build():
    parts = []
    # 10mm rubber non-slip backing
    parts.append(s3d.material(
        s3d.at(s3d.box("non_slip_backing", 1800, 1200, 10), z=0), *RUBBER))
    # 8mm woven tiles, butt-jointed edge to edge
    tiles = [
        ("field_tile_south", 400, -400, OATMEAL),
        ("mustard_band_tile", 200, -100, MUSTARD),
        ("slate_band_tile", 200, 100, SLATE),
        ("field_tile_north", 400, 400, OATMEAL),
    ]
    for name, depth, yc, mat in tiles:
        parts.append(s3d.material(
            s3d.at(s3d.box(name, 1800, depth, 8), y=yc, z=10), *mat))
    return s3d.assembly("rug_living_medium_geometric", *parts)
