"""C12 school entrance: brick wall and a real hinged, glazed single door.

Exact 3000 x 200 x 3000 mm envelope. Separate left/right structural panels and
lintel frame a 1200 x 2200 mm walkthrough. The grouped leaf has a true cut vision
panel, translucent glass, lower panel, push bar and hinge straps. `leaf_hinge`
turns about Z through 0..90 degrees on the left panel's inner bottom face.
"""
import sand3d as s3d

W, T, H = 3000, 200, 3000
OW, OH = 1200, 2200
LEAF_W, LEAF_H, LEAF_T = 1184, 2160, 48

BRICK_CORE = ("concrete", "#71352d")
BRICK_RED = ("concrete", "#a64d3b")
BRICK_BROWN = ("concrete", "#843b30")
STONE = ("concrete", "#c9c0aa")
DOOR_PAINT = ("painted_metal", "#38656b")
DOOR_DARK = ("painted_metal", "#294b51")
GLASS = ("glass", "#91b8bd")
BRASS = ("brass", "#c9a24a")
IRON = ("painted_metal", "#343b3c")

PIECE_META = {
    "mass_kg": {"leaf_hinge": 38.0},
    "no_collider": ["brick_relief_red", "brick_relief_brown", "stone_trim"],
}


def _overlaps(xa, xb, za, zb, rect):
    rx0, rx1, rz0, rz1 = rect
    return xa < rx1 and xb > rx0 and za < rz1 and zb > rz0


def _brick_relief():
    buckets = {"brick_relief_red": [], "brick_relief_brown": []}
    doorway = (-680, 680, 0, 2340)
    for row, z0 in enumerate(range(280, 2820, 220)):
        z1 = z0 + 170
        if (z0 < 2340 and z1 > 2200) or z1 > 2820:
            continue
        pitch = 556
        start = -1500 - (278 if row % 2 else 0)
        col = 0
        while start < 1500:
            xa, xb = max(-1500, start), min(1500, start + 540)
            if xb - xa >= 40 and not _overlaps(xa, xb, z0, z1, doorway):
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
        s3d.material(s3d.at(s3d.box("lintel_band", W, T, 140), z=OH), *STONE),
        s3d.material(s3d.at(s3d.box("coping", W, T, 180), z=2820), *STONE),
        s3d.material(s3d.at(s3d.box("door_jamb", 80, T, OH), x=-640, z=0), *STONE),
        s3d.material(s3d.at(s3d.box("door_jamb", 80, T, OH), x=640, z=0), *STONE),
    ]
    return s3d.join(parts[0], *parts[1:])


def _door_leaf():
    slab = s3d.material(
        s3d.at(s3d.box("door_slab", LEAF_W, LEAF_T, LEAF_H), y=-20, z=0),
        *DOOR_PAINT,
    )
    vision_cut = s3d.at(s3d.box("vision_cut", 600, 100, 600), y=-20, z=1250)
    slab = s3d.cut(slab, vision_cut)

    glass = s3d.material(
        s3d.at(s3d.box("vision_glass", 560, 8, 560), y=-20, z=1270),
        *GLASS,
        opacity=0.35,
    )
    lower_panel = s3d.material(
        s3d.at(s3d.box("lower_panel", 860, 12, 620), y=-50, z=260),
        *DOOR_DARK,
    )
    push_bar = s3d.material(
        s3d.at(s3d.box("push_bar", 760, 40, 50), y=-64, z=1000),
        *BRASS,
    )
    mounts = [
        s3d.material(
            s3d.at(s3d.box("push_mount", 44, 20, 90), x=x, y=-54, z=980),
            *IRON,
        )
        for x in (-320, 320)
    ]
    straps = [
        s3d.material(
            s3d.at(s3d.box("hinge_strap", 160, 12, 60), x=-502, y=-50, z=z),
            *IRON,
        )
        for z in (200, 1780)
    ]
    leaf = s3d.group("school_door_leaf", slab, glass, lower_panel, push_bar, *mounts, *straps)
    return s3d.at(leaf, x=-OW / 2, z=20, anchor="-X-Z")


def build():
    side = (W - OW) / 2
    panel_left = s3d.material(
        s3d.at(s3d.box("panel_left", side, T, H), x=-(W / 2 - side / 2), z=0),
        *BRICK_CORE,
    )
    panel_right = s3d.material(
        s3d.at(s3d.box("panel_right", side, T, H), x=+(W / 2 - side / 2), z=0),
        *BRICK_CORE,
    )
    lintel = s3d.material(
        s3d.at(s3d.box("lintel", OW, T, H - OH), z=OH),
        *BRICK_CORE,
    )
    door_leaf = _door_leaf()
    s3d.joint(
        "leaf_hinge",
        door_leaf,
        on=s3d.bbox(panel_left, "+X-Z"),
        kind="revolute",
        axis="Z",
        range=(0, 90),
    )
    return s3d.assembly(
        "wall_school_door_3x3",
        panel_left,
        panel_right,
        lintel,
        *_brick_relief(),
        _stone_trim(),
        door_leaf,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_school_door_3x3.glb")
