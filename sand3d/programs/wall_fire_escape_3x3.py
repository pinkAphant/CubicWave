"""wall_fire_escape_3x3 — brick walk-up wall with an exterior fire escape.

The same two real window openings as wall_apartment_brick_3x3, plus a slatted
platform at Z = 860..900, thin open railings, and a diagonal ladder suggestion.
All ironwork sits on the exterior -Y face; total depth stays below 1200 mm.
Separate bar primitives avoid boolean-join triangulation and keep it low-poly.
"""
import math

import sand3d as s3d

W, T, H = 3000, 200, 3000
WIN_W, WIN_H, SILL_Z = 800, 1200, 900
SILL_H = 60
WIN_X = (-750, 750)

BRICK = ("concrete", "#A85642")
STONE = ("concrete", "#D8C5A5")
IRON = ("painted_metal", "#283234")


def _wall_and_sills():
    wall = s3d.material(s3d.box("fire_escape_wall", W, T, H), *BRICK)
    cuts = [
        s3d.at(
            s3d.box("window_cut", WIN_W, T + 80, WIN_H + SILL_H),
            x=cx,
            z=SILL_Z - SILL_H,
        )
        for cx in WIN_X
    ]
    wall = s3d.cut(wall, *cuts)
    sills = [
        s3d.material(
            s3d.at(
                s3d.box(f"window_sill_{side}", WIN_W, T, SILL_H),
                x=cx,
                z=SILL_Z - SILL_H,
            ),
            *STONE,
        )
        for side, cx in zip(("left", "right"), WIN_X)
    ]
    return wall, sills


def _platform():
    parts = []
    for i in range(9):
        parts.append(s3d.material(
            s3d.at(
                s3d.box(f"platform_slat_{i}", 180, 700, 40),
                x=(i - 4) * 230,
                y=-470,
                z=860,
            ),
            *IRON,
        ))
    for side, x in zip(("left", "right"), (-1100, 1100)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"platform_edge_{side}", 80, 740, 40), x=x, y=-470, z=860),
            *IRON,
        ))
    for side, y in zip(("front", "back"), (-820, -120)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"platform_edge_{side}", 2280, 40, 40), y=y, z=860),
            *IRON,
        ))
    return parts


def _railings():
    parts = []
    for i, x in enumerate((-1100, 0, 1100, -550, 550)):
        width = 40 if x in (-1100, 0, 1100) else 30
        parts.append(s3d.material(
            s3d.at(s3d.box(f"railing_vertical_{i}", width, width, 900), x=x, y=-820, z=900),
            *IRON,
        ))
    parts.append(s3d.material(
        s3d.at(s3d.box("railing_front_top", 2240, 40, 40), y=-820, z=1800),
        *IRON,
    ))
    parts.append(s3d.material(
        s3d.at(s3d.box("railing_front_mid", 2240, 30, 30), y=-820, z=1320),
        *IRON,
    ))
    for side, x in zip(("left", "right"), (-1100, 1100)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"railing_side_top_{side}", 40, 740, 40), x=x, y=-470, z=1800),
            *IRON,
        ))
    return parts


def _ladder():
    # Two stringers rise 720 mm over a 500 mm run; four honest open rungs.
    length = round(math.hypot(500, 720))
    angle = math.degrees(math.atan2(720, 500))
    parts = [
        s3d.material(
            s3d.at(
                s3d.box(f"ladder_stringer_{i}", length, 30, 40),
                x=-770,
                y=y,
                z=480,
                ry=-angle,
                anchor="center",
            ),
            *IRON,
        )
        for i, y in enumerate((-690, -850))
    ]
    for i, t in enumerate((0.18, 0.42, 0.66, 0.86)):
        parts.append(s3d.material(
            s3d.at(
                s3d.box(f"ladder_rung_{i}", 60, 200, 30),
                x=round(-1020 + 500 * t),
                y=-770,
                z=round(120 + 720 * t),
                anchor="center",
            ),
            *IRON,
        ))
    return parts


def build():
    wall, sills = _wall_and_sills()
    return s3d.assembly(
        "wall_fire_escape_3x3",
        wall,
        *sills,
        *_platform(),
        *_railings(),
        *_ladder(),
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_fire_escape_3x3.glb")
