"""wall_glass_partition_door — commercial aluminum-and-glass partition with hinged door (3000 x 200 x 3000).

Brushed aluminum outer stiles, bottom wing sills, and full top header (`alu_trim`,
no_collider) frame twin glass side panels (`panel_left`, `panel_right`) and an
aluminum `lintel` over a clear 900 x 2100 doorway with a hinged crystal glass door.
"""
import sand3d as s3d

W, D, H = 3000, 200, 3000
OPEN_W, OPEN_H = 900, 2100
STILE_W, SILL_H = 80, 80
SIDE_GLASS_W = (W - OPEN_W) // 2 - STILE_W  # 970 mm

GLASS_PANEL = ("glass", "#96def5")
GLASS_DOOR = ("glass", "#89d9f5")
ALUMINIUM = ("aluminium", "#cfd6df")
CHROME = ("chrome", "#e6e8ea")

PIECE_META = {
    "mass_kg": {"leaf_hinge": 28.0},
    "no_collider": ["alu_trim"],
}


def build_door_leaf():
    frame_alu = s3d.cut(
        s3d.material(s3d.box("door_frame", OPEN_W, 44, OPEN_H), *ALUMINIUM),
        s3d.at(s3d.box("glass_cut", 760, 60, 1900), z=100),
    )

    door_glass = s3d.material(
        s3d.at(s3d.box("door_glass", 760, 14, 1900), z=100),
        *GLASS_DOOR,
        opacity=0.45,
    )

    handle = s3d.material(
        s3d.at(s3d.box("door_handle", 22, 16, 460), x=415, y=-44, z=820),
        *CHROME,
    )
    standoffs = [
        s3d.material(
            s3d.at(s3d.box("standoff", 16, 16, 16), x=415, y=sy * 30, z=sz),
            *CHROME,
        )
        for sy in (-1, 1)
        for sz in (850, 1230)
    ]
    handle = s3d.join(
        handle,
        s3d.material(s3d.at(s3d.box("bar_back", 22, 16, 460), x=415, y=44, z=820), *CHROME),
        *standoffs,
    )

    leaf = s3d.group("door_leaf", frame_alu, door_glass, handle)
    return s3d.at(leaf, x=-OPEN_W / 2, y=0, z=0, anchor="-X-Z")


def build():
    # Wing glass panels sit cleanly inside outer stiles, sills, and top header
    panel_left = s3d.material(
        s3d.at(
            s3d.box("panel_left", SIDE_GLASS_W, 160, H - 2 * SILL_H),
            x=-(OPEN_W / 2 + SIDE_GLASS_W / 2),
            y=0,
            z=SILL_H,
        ),
        *GLASS_PANEL,
        opacity=0.42,
    )
    panel_right = s3d.material(
        s3d.at(
            s3d.box("panel_right", SIDE_GLASS_W, 160, H - 2 * SILL_H),
            x=+(OPEN_W / 2 + SIDE_GLASS_W / 2),
            y=0,
            z=SILL_H,
        ),
        *GLASS_PANEL,
        opacity=0.42,
    )
    lintel = s3d.material(
        s3d.at(s3d.box("lintel", OPEN_W, 180, H - OPEN_H - SILL_H), y=0, z=OPEN_H),
        *ALUMINIUM,
    )

    # Outer stiles, wing bottom sills (leaving doorway Z=0 open), and top header
    alu_trim = s3d.material(
        s3d.at(s3d.box("alu_trim", STILE_W, D, H), x=-(W - STILE_W) / 2, y=0, z=0),
        *ALUMINIUM,
    )
    alu_trim = s3d.join(
        alu_trim,
        s3d.material(
            s3d.at(s3d.box("post_r", STILE_W, D, H), x=+(W - STILE_W) / 2, y=0, z=0),
            *ALUMINIUM,
        ),
        s3d.material(
            s3d.at(
                s3d.box("sill_l", SIDE_GLASS_W, D, SILL_H),
                x=-(OPEN_W / 2 + SIDE_GLASS_W / 2),
                y=0,
                z=0,
            ),
            *ALUMINIUM,
        ),
        s3d.material(
            s3d.at(
                s3d.box("sill_r", SIDE_GLASS_W, D, SILL_H),
                x=+(OPEN_W / 2 + SIDE_GLASS_W / 2),
                y=0,
                z=0,
            ),
            *ALUMINIUM,
        ),
        s3d.material(
            s3d.at(s3d.box("header", W - 2 * STILE_W, D, SILL_H), x=0, y=0, z=H - SILL_H),
            *ALUMINIUM,
        ),
    )

    door_leaf = build_door_leaf()
    s3d.joint(
        "leaf_hinge",
        door_leaf,
        on=s3d.bbox(panel_left, "+X-Z"),
        axis="Z",
        range=(0, 90),
    )

    return s3d.assembly(
        "wall_glass_partition_door",
        panel_left,
        panel_right,
        lintel,
        alu_trim,
        door_leaf,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_glass_partition_door_3x3.glb")
