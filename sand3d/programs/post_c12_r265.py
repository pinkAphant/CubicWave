"""C12 12-gon corner post: circumradius 0.265 m, height 3.002 m, 20 mm top/bottom chamfers.

Vertices sit at (k + 0.5) * 30 deg so the 12 flat faces align with C12 lattice
directions (k * 30 deg). Flat cap and base span Z in [0, 3002] mm; X/Y flat-to-flat
span is 2 * 265 * cos(15 deg) = 511.941 mm.
"""
import math

import sand3d as s3d

RADIUS_MM = 265.0
HEIGHT_MM = 3002.0
CHAMFER_MM = 20.0
STUCCO = ("concrete", "#f5dcc0")

PIECE_META = {
    "roles": {"post": "post"},
    "shapes": {
        "post": {
            "type": "cylinder",
            "cylinder": {
                "radiusBottom": 0.265,
                "radiusTop": 0.265,
                "height": 3.002,
            },
        }
    },
}


def build(r=RADIUS_MM, h=HEIGHT_MM, ch=CHAMFER_MM):
    pts = [
        (
            r * math.cos(math.radians(15.0 + 30.0 * k)),
            r * math.sin(math.radians(15.0 + 30.0 * k)),
        )
        for k in range(12)
    ]
    post = s3d.chamfer(s3d.extrude("post", s3d.poly(pts), h),
                       ch, ["top", "bottom"])
    post = s3d.material(post, *STUCCO)
    return s3d.assembly("post_c12_r265", post)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/post_c12_r265.glb")
