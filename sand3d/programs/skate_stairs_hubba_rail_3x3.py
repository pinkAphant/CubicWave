"""skate_stairs_hubba_rail_3x3 — 3000 x 3000 x 1500 THPS School II 7-Stair Set + Twin Hubbas + Down-Rail.

Drops from the 1500 mm half-storey deck (y in [+700, +1500]) down 7 wide concrete
steps to the 200 mm plaza floor (y in [-1500, -700]), flanked by twin angled dark
granite hubba ledges with steel coping and a center yellow/chrome down-rail!
"""
import sand3d as s3d

W, D, H = 3000, 3000, 1500
SLAB_H = 200
DECK_H = 1500

CONCRETE = ("concrete", "#d8d4c8")
GRANITE = ("marble", "#2d333b")
COPING = ("chrome", "#c8d0d8")
YELLOW = ("painted_metal", "#f2b705")

PIECE_META = {
    "colliderMode": "trimesh",
    "no_collider": ["hubba_coping_l", "hubba_coping_r"],
    "roles": {
        "stair_body": "skate_stairs",
        "hubba_l": "grind_ledge",
        "hubba_r": "grind_ledge",
        "down_rail": "grind_rail",
        "hubba_coping_l": "grind_coping",
        "hubba_coping_r": "grind_coping",
    },
}


def _stair_profile():
    # (z, y) profile for 7 steps descending from y = +700 (z = 1500) to y = -700 (z = 200)
    pts = [(0, -D / 2), (0, D / 2), (DECK_H, D / 2), (DECK_H, 700)]
    n_steps = 7
    step_y = 1400.0 / n_steps       # 200 mm going
    step_z = (DECK_H - SLAB_H) / n_steps  # 185.714 mm rise
    for k in range(n_steps):
        y_curr = 700.0 - k * step_y
        y_next = 700.0 - (k + 1) * step_y
        z_next = DECK_H - (k + 1) * step_z
        pts.append((round(z_next, 3), round(y_curr, 3)))
        pts.append((round(z_next, 3), round(y_next, 3)))
    pts.append((SLAB_H, -D / 2))
    return pts


def _hubba_profile(extra_z=280):
    pts = [
        (0, -D / 2),
        (0, D / 2),
        (DECK_H, D / 2),
        (DECK_H, 750),
        (SLAB_H + extra_z, -750),
        (SLAB_H, -850),
        (SLAB_H, -D / 2),
    ]
    return pts


def build():
    stairs = s3d.at(s3d.extrude("stair_body", s3d.poly(_stair_profile()), W - 760),
                    ry=-90, x=(W - 760) / 2)
    stairs = s3d.material(stairs, *CONCRETE)

    # Twin sloped granite hubba walls on left (-X) and right (+X)
    hubba_l = s3d.at(s3d.extrude("hubba_l", s3d.poly(_hubba_profile()), 380),
                     ry=-90, x=-W / 2 + 380)
    hubba_r = s3d.at(s3d.extrude("hubba_r", s3d.poly(_hubba_profile()), 380),
                     ry=-90, x=W / 2)
    s3d.material(hubba_l, *GRANITE)
    s3d.material(hubba_r, *GRANITE)

    # Sloped hubba coping strips & center yellow down-rail
    cop_pts = [(DECK_H - 36, 750), (DECK_H, 750), (SLAB_H + 280, -750), (SLAB_H + 244, -750)]
    cop_l = s3d.material(
        s3d.at(s3d.extrude("hubba_coping_l", s3d.poly(cop_pts), 60), ry=-90, x=-W / 2 + 380),
        *COPING)
    cop_r = s3d.material(
        s3d.at(s3d.extrude("hubba_coping_r", s3d.poly(cop_pts), 60), ry=-90, x=W / 2 - 320),
        *COPING)

    # Center yellow down-rail + vertical stanchions
    rail_pts = [
        (SLAB_H, -950),
        (SLAB_H, -890),
        (SLAB_H + 380, -890),
        (DECK_H - 60, 750),
        (DECK_H, 750),
        (DECK_H, 810),
        (DECK_H - 20, 810),
        (SLAB_H + 440, -950),
    ]
    down_rail = s3d.material(
        s3d.at(s3d.extrude("down_rail", s3d.poly(rail_pts), 56), ry=-90, x=28),
        *YELLOW)

    return s3d.assembly("skate_stairs_hubba_rail_3x3", stairs, hubba_l, hubba_r,
                        down_rail, cop_l, cop_r)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/skate_stairs_hubba_rail_3x3.glb")
