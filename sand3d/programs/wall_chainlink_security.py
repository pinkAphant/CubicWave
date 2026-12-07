"""wall_chainlink_security — jersey barrier + perimeter chainlink security fence (3000 x 200 x 3000).

Concrete jersey base, galvanized posts and split bay rails, continuous translucent
fence collider (`fence_panel`), and criss-crossing diagonal diamond mesh bars.
"""
import math

import sand3d as s3d

W, D, H = 3000, 200, 3000
BASE_H = 400
POST_W = 100
BAY_W = 1350  # (3000 - 3 * 100) / 2

CONCRETE = ("concrete", "#9c9a92")
STEEL_POST = ("steel", "#aeb5bc")
STEEL_MESH = ("steel", "#7f878f")
FENCE_GLASS = ("glass", "#9eb0bd")

PIECE_META = {
    "no_collider": ["mesh_bars"],
}


def _build_mesh_bars():
    bays_x = [(-1394, -56), (56, 1394)]
    bays_z = [(406, 1694), (1766, 2934)]
    pitch = 240.0
    sqrt2 = math.sqrt(2.0)
    bars = []

    for xa, xb in bays_x:
        for za, zb in bays_z:
            # Slope +1 bars (z = x + c, ry = -45) at Y = -16
            c = math.ceil((za - xb) / pitch) * pitch
            c_max = zb - xa
            while c <= c_max:
                x0 = max(xa, za - c)
                x1 = min(xb, zb - c)
                if x1 - x0 >= 80:
                    mx = 0.5 * (x0 + x1)
                    bars.append(
                        s3d.material(
                            s3d.at(
                                s3d.box("mesh_bars", (x1 - x0) * sqrt2, 10, 12),
                                x=mx,
                                y=-16,
                                z=mx + c,
                                ry=-45,
                                anchor="center",
                            ),
                            *STEEL_MESH,
                        )
                    )
                c += pitch

            # Slope -1 bars (z = -x + c, ry = +45) at Y = +16
            c = math.ceil((za + xa) / pitch) * pitch
            c_max = zb + xb
            while c <= c_max:
                x0 = max(xa, c - zb)
                x1 = min(xb, c - za)
                if x1 - x0 >= 80:
                    mx = 0.5 * (x0 + x1)
                    bars.append(
                        s3d.material(
                            s3d.at(
                                s3d.box("mesh_bars", (x1 - x0) * sqrt2, 10, 12),
                                x=mx,
                                y=16,
                                z=-mx + c,
                                ry=45,
                                anchor="center",
                            ),
                            *STEEL_MESH,
                        )
                    )
                c += pitch
    return s3d.join(bars[0], *bars[1:])


def build():
    jersey_base = s3d.material(
        s3d.at(s3d.box("jersey_base", W, D, BASE_H), y=0, z=0),
        *CONCRETE,
    )
    post_l = s3d.material(
        s3d.at(s3d.box("post_l", POST_W, POST_W, H - BASE_H), x=-1450, y=0, z=BASE_H),
        *STEEL_POST,
    )
    post_c = s3d.material(
        s3d.at(s3d.box("post_c", POST_W, POST_W, H - BASE_H), x=0, y=0, z=BASE_H),
        *STEEL_POST,
    )
    post_r = s3d.material(
        s3d.at(s3d.box("post_r", POST_W, POST_W, H - BASE_H), x=1450, y=0, z=BASE_H),
        *STEEL_POST,
    )

    rail_top = s3d.join(
        s3d.material(s3d.at(s3d.box("rail_top", BAY_W, 60, 60), x=-725, y=0, z=2940), *STEEL_POST),
        s3d.material(s3d.at(s3d.box("rail_top_r", BAY_W, 60, 60), x=725, y=0, z=2940), *STEEL_POST),
    )
    rail_mid = s3d.join(
        s3d.material(s3d.at(s3d.box("rail_mid", BAY_W, 60, 60), x=-725, y=0, z=1700), *STEEL_POST),
        s3d.material(s3d.at(s3d.box("rail_mid_r", BAY_W, 60, 60), x=725, y=0, z=1700), *STEEL_POST),
    )

    panes = [
        s3d.material(
            s3d.at(s3d.box("fence_panel", BAY_W, 16, dz), x=cx, y=0, z=z0),
            *FENCE_GLASS,
            opacity=0.22,
        )
        for cx in (-725, 725)
        for z0, dz in ((400, 1300), (1760, 1180))
    ]
    fence_panel = s3d.join(panes[0], *panes[1:])

    mesh_bars = _build_mesh_bars()

    return s3d.assembly(
        "wall_chainlink_security",
        jersey_base,
        post_l,
        post_c,
        post_r,
        rail_top,
        rail_mid,
        fence_panel,
        mesh_bars,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_chainlink_security_3x3.glb")
