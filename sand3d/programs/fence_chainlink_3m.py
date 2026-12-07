"""C12 school fence: 3000 mm galvanized chainlink segment, 1800 mm tall.

Two square posts, top and bottom rails, and 24 clipped diagonal box slats suggest
diamond mesh. The slats are deliberately simple geometry, not woven wire: 288
mesh triangles, 336 triangles for the complete fence.
"""
import math

import sand3d as s3d

W, H = 3000, 1800
POST_W = 80
MESH_X = (-1400, 1400)
MESH_Z = (180, 1680)
PITCH = 360

STEEL_POST = ("steel", "#9aa6a5")
STEEL_RAIL = ("steel", "#7e8b8c")
STEEL_MESH = ("steel", "#596768")

PIECE_META = {"no_collider": ["diamond_mesh"]}


def _diamond_mesh():
    xa, xb = MESH_X
    za, zb = MESH_Z
    sqrt2 = math.sqrt(2.0)
    bars = []

    # Slope +1 at Y=-12, then slope -1 at Y=+12: a sparse diamond suggestion.
    c = math.ceil((za - xb) / PITCH) * PITCH
    while c <= zb - xa:
        x0, x1 = max(xa, za - c), min(xb, zb - c)
        if x1 - x0 >= 80:
            mx = (x0 + x1) / 2
            bar = s3d.at(
                s3d.box("diamond_mesh", (x1 - x0) * sqrt2, 8, 12),
                x=mx,
                y=-12,
                z=mx + c,
                ry=-45,
                anchor="center",
            )
            bars.append(s3d.material(bar, *STEEL_MESH))
        c += PITCH

    c = math.ceil((za + xa) / PITCH) * PITCH
    while c <= zb + xb:
        x0, x1 = max(xa, c - zb), min(xb, c - za)
        if x1 - x0 >= 80:
            mx = (x0 + x1) / 2
            bar = s3d.at(
                s3d.box("diamond_mesh", (x1 - x0) * sqrt2, 8, 12),
                x=mx,
                y=12,
                z=-mx + c,
                ry=45,
                anchor="center",
            )
            bars.append(s3d.material(bar, *STEEL_MESH))
        c += PITCH

    return s3d.join(bars[0], *bars[1:])


def build():
    post_l = s3d.material(
        s3d.at(s3d.box("post_left", POST_W, POST_W, H), x=-1460, z=0),
        *STEEL_POST,
    )
    post_r = s3d.material(
        s3d.at(s3d.box("post_right", POST_W, POST_W, H), x=1460, z=0),
        *STEEL_POST,
    )
    rail_top = s3d.material(
        s3d.at(s3d.box("rail_top", W, 50, 60), z=1740),
        *STEEL_RAIL,
    )
    rail_bottom = s3d.material(
        s3d.at(s3d.box("rail_bottom", 2840, 40, 40), z=140),
        *STEEL_RAIL,
    )
    return s3d.assembly(
        "fence_chainlink_3m",
        post_l,
        post_r,
        rail_top,
        rail_bottom,
        _diamond_mesh(),
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/fence_chainlink_3m.glb")
