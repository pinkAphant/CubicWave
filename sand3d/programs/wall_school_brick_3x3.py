"""C12 school wall: red/brown brick, two open windows, limestone bands.

Exact 3000 x 200 x 3000 mm envelope, X in [-1500, +1500], Y in
[-100, +100], Z in [0, 3000]. Two 800 x 1100 mm openings are cut through
the structural core at Z = 1000; shallow staggered brickwork never covers them.
"""
import sand3d as s3d

W, T, H = 3000, 200, 3000
WIN_W, WIN_H, WIN_Z = 800, 1100, 1000
WIN_X = (-750, 750)

BRICK_CORE = ("concrete", "#71352d")
BRICK_RED = ("concrete", "#a64d3b")
BRICK_BROWN = ("concrete", "#843b30")
STONE = ("concrete", "#c9c0aa")

PIECE_META = {
    "no_collider": ["brick_relief_red", "brick_relief_brown", "stone_trim"],
}


def _overlaps(xa, xb, za, zb, rect):
    rx0, rx1, rz0, rz1 = rect
    return xa < rx1 and xb > rx0 and za < rz1 and zb > rz0


def _brick_relief():
    """Staggered 10 mm-deep brick faces in Y in [-100, -90]."""
    protected = [
        (cx - 480, cx + 480, 930, 2240)
        for cx in WIN_X
    ]
    buckets = {"brick_relief_red": [], "brick_relief_brown": []}
    for row, z0 in enumerate(range(280, 2820, 220)):
        z1 = z0 + 170
        if z0 < 250 or (z0 < 2240 and z1 > 2100) or z1 > 2820:
            continue
        pitch = 556
        start = -1500 - (278 if row % 2 else 0)
        col = 0
        while start < 1500:
            xa, xb = max(-1500, start), min(1500, start + 540)
            if xb - xa >= 40 and not any(
                _overlaps(xa, xb, z0, z1, rect) for rect in protected
            ):
                key = "brick_relief_brown" if (row + col) % 4 == 0 else "brick_relief_red"
                brick = s3d.at(
                    s3d.box(key, xb - xa, 10, 170),
                    x=(xa + xb) / 2,
                    y=-95,
                    z=z0,
                )
                buckets[key].append(s3d.material(brick, *(BRICK_BROWN if key.endswith("brown") else BRICK_RED)))
            start += pitch
            col += 1
    return [s3d.join(items[0], *items[1:]) for items in buckets.values()]


def _stone_trim():
    parts = [
        s3d.material(s3d.at(s3d.box("plinth", W, T, 250), z=0), *STONE),
        s3d.material(s3d.at(s3d.box("lintel_band", W, T, 140), z=2100), *STONE),
        s3d.material(s3d.at(s3d.box("coping", W, T, 180), z=2820), *STONE),
    ]
    for cx in WIN_X:
        parts.extend([
            s3d.material(
                s3d.at(s3d.box("window_sill", 960, T, 70), x=cx, z=930),
                *STONE,
            ),
            s3d.material(
                s3d.at(s3d.box("window_jamb", 80, T, WIN_H), x=cx - 440, z=WIN_Z),
                *STONE,
            ),
            s3d.material(
                s3d.at(s3d.box("window_jamb", 80, T, WIN_H), x=cx + 440, z=WIN_Z),
                *STONE,
            ),
        ])
    return s3d.join(parts[0], *parts[1:])


def build():
    core = s3d.material(s3d.at(s3d.box("brick_core", W, 190, H), y=5, z=0), *BRICK_CORE)
    cuts = [
        s3d.at(s3d.box("window_cut", WIN_W, T + 40, WIN_H), x=cx, z=WIN_Z)
        for cx in WIN_X
    ]
    core = s3d.cut(core, *cuts)
    return s3d.assembly(
        "wall_school_brick_3x3",
        core,
        *_brick_relief(),
        _stone_trim(),
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_school_brick_3x3.glb")
