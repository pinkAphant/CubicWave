"""Low but standing-usable igloo tunnel: 1800 x 2200 mm clear, no floor slab."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sand3d as s3d
from c12_igloo_common import ICE, PACKED_SNOW

CLEAR_WIDTH_MM = 1800
CLEAR_HEIGHT_MM = 2200
LENGTH_MM = 1700
WALL_MM = 300
ROOF_MM = 300


def build():
    left = s3d.at(s3d.box("tunnel_wall_left", WALL_MM, LENGTH_MM, CLEAR_HEIGHT_MM),
                  x=-(CLEAR_WIDTH_MM + WALL_MM) / 2, y=-LENGTH_MM / 2)
    right = s3d.at(s3d.box("tunnel_wall_right", WALL_MM, LENGTH_MM, CLEAR_HEIGHT_MM),
                   x=(CLEAR_WIDTH_MM + WALL_MM) / 2, y=-LENGTH_MM / 2)
    roof = s3d.at(s3d.box("tunnel_snow_roof", CLEAR_WIDTH_MM + 2 * WALL_MM,
                          LENGTH_MM, ROOF_MM), y=-LENGTH_MM / 2, z=CLEAR_HEIGHT_MM)
    for part in (left, right):
        s3d.material(part, *ICE)
    s3d.material(roof, *PACKED_SNOW)
    return s3d.assembly("c12_igloo_tunnel", left, right, roof)


if __name__ == "__main__":
    s3d.export(build(), "delivery/igloo/c12_igloo_tunnel.glb")
