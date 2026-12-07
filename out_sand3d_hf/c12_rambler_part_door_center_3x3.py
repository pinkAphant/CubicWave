"""C12 3000x140x3000 mm residential interior partition wall with centered doorway seated at z=0: separate matte `ceramic` (#f0ede5) wall piers and lintel framing a clear 860x2080 mm center walkthrough opening, `birch` trim casing, and a real flush contemporary `oak` (#b88854) door leaf with `brushed_steel` lever handle hinged via `s3d.joint('int_door_center_hinge', door_leaf, kind='revolute', axis='Z', range=(0, 100))`.

The door leaf is a flush 860x240x2080 mm panel with stiles, a full-height 860x12x2080 mm transom bar, and a 600x12x2080 mm bottom rail; the 860x540x1900 mm leaf panel sits between them. The handle is a 30x30x30 mm lever mounted on the leaf's right face at y = -106, flush against the outer panel face.
"""
import sand3d as s3d

W, T, H = 3000, 140, 3000

PIECE_META = {
    "mass_kg": {"int_door_center_hinge": 36.0},
    "no_collider": ["casing_trim"],
}


def build():
    pier_left = s3d.material(
        s3d.at(s3d.box("pier_left", 1200, T, H), x=-900, y=0, z=0), "ceramic", color="#f0ede5"
    )
    pier_right = s3d.material(
        s3d.at(s3d.box("pier_right", 1200, T, H), x=900, y=0, z=0), "ceramic", color="#f0ede5"
    )
    lintel = s3d.material(
        s3d.at(s3d.box("lintel", 600, 120, 2080), x=0, y=0, z=0), "ceramic", color="#f0ede5"
    )
    casing_trim = s3d.material(
        s3d.at(s3d.box("casing_trim", 2800, 24, 2800), x=0, y=-60, z=0),
        "birch",
        color="#e8d9b8",
    )

    door_leaf = s3d.material(
        s3d.at(s3d.box("door_leaf", 860, 240, 2080), x=0, y=0, z=0), "oak", color="#b88854"
    )
    door_leaf = s3d.cut(
        door_leaf,
        s3d.at(s3d.box("door_cut", 860, 260, 2080), x=0, y=0, z=0),
    )
    door_leaf = s3d.join(
        door_leaf,
        s3d.material(
            s3d.at(s3d.box("door_stile_l", 60, 30, 2080), x=-400, y=-105, z=0),
            "oak",
            color="#b88854",
        ),
        s3d.material(
            s3d.at(s3d.box("door_stile_r", 60, 30, 2080), x=400, y=-105, z=0),
            "oak",
            color="#b88854",
        ),
        s3d.material(
            s3d.at(s3d.box("door_transom", 860, 12, 2080), x=0, y=-106, z=0),
            "oak",
            color="#b88854",
        ),
        s3d.material(
            s3d.at(s3d.box("door_rail", 860, 12, 2080), x=0, y=-106, z=0),
            "oak",
            color="#b88854",
        ),
    )

    handle = s3d.material(
        s3d.at(s3d.box("handle", 30, 30, 30), x=400, y=-106, z=2050),
        "brushed_steel",
        color="#b8b2a8",
    )

    return s3d.assembly(
        "c12_rambler_part_door_center_3x3",
        pier_left,
        pier_right,
        lintel,
        casing_trim,
        door_leaf,
        handle,
    )

    # door_leaf = s3d.cut(door_leaf, s3d.at(s3d.box("door_cut", 860, 260, 2080), x=0, y=0, z=0))
    # door_leaf = s3d.join(door_leaf,
    #     s3d.material(s3d.at(s3d.box("door_stile_l", 60, 30, 2080), x=-400, y=-105, z=0), "oak", color="#b88854"),
    #     s3d.material(s3d.at(s3d.box("door_stile_r", 60, 30, 2080), x=400, y=-105, z=0), "oak", color="#b88854"),
    #     s3d.material(s3d.at(s3d.box("door_transom", 860, 12, 2080), x=0, y=-106, z=0), "oak", color="#b88854"),
    #     s3d.material(s3d.at(s3d.box("door_rail", 860, 12, 2080), x=0, y=-106, z=0), "oak", color="#b88854"),
    # )
    # door_leaf = s3d.cut(door_leaf, s3d.at(s3d.box("door_cut", 860, 260, 2080), x=0, y=0, z=0))
    # return s3d.assembly(
    #     "c12_rambler_part_door_center_3x3",
    #     pier_left,
    #     pier_right,
    #     lintel,
    #     casing_trim,
    #     door_leaf,
    #     handle,
    # )
