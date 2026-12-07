"""wall_garage_rollup — industrial garage bay with articulated roll-up shutter (3000 x 240 x 3000).

Doorframe leaves a 2400 x 2100 walkthrough opening clear beneath the concrete
lintel and projecting dark roll-up hood casing. The corrugated steel shutter
leaf slides vertically along +Z on a prismatic joint (`shutter_raise`).
"""
import sand3d as s3d

W, H, CORE_T = 3000, 3000, 200
OPEN_W, OPEN_H = 2400, 2100
SIDE_W = (W - OPEN_W) // 2

CONCRETE = ("concrete", "#6f7378")
HOOD_DARK = ("painted_metal", "#30363e")
SHUTTER_STEEL = ("steel", "#a5acb4")
HANDLE_YELLOW = ("painted_metal", "#e6b822")

PIECE_META = {
    "mass_kg": {"shutter_raise": 48.0},
}


def build_shutter():
    plate = s3d.material(
        s3d.at(s3d.box("shutter_steel", 2380, 28, OPEN_H), y=-74, z=0),
        *SHUTTER_STEEL,
    )
    # 2 mm overlap into plate (Y in [-100, -86]) so union has zero co-planar seam
    ribs = [
        s3d.material(
            s3d.at(s3d.box("rib", 2380, 14, 120), y=-93, z=180 + i * 195),
            *SHUTTER_STEEL,
        )
        for i in range(10)
    ]
    plate = s3d.at(s3d.join(plate, *ribs), z=0)

    handle_bar = s3d.material(
        s3d.at(s3d.box("handle_bar", 2380, 12, 60), y=-94, z=40),
        *HANDLE_YELLOW,
    )
    return s3d.group("shutter_leaf", plate, handle_bar)


def build():
    panel_left = s3d.material(
        s3d.at(s3d.box("panel_left", SIDE_W, CORE_T, H), x=-(W - SIDE_W) / 2, y=0, z=0),
        *CONCRETE,
    )
    panel_right = s3d.material(
        s3d.at(s3d.box("panel_right", SIDE_W, CORE_T, H), x=+(W - SIDE_W) / 2, y=0, z=0),
        *CONCRETE,
    )
    lintel = s3d.material(
        s3d.at(s3d.box("lintel", OPEN_W, CORE_T, H - OPEN_H), y=0, z=OPEN_H),
        *CONCRETE,
    )
    hood_box = s3d.material(
        s3d.at(s3d.box("hood_box", 2500, 40, 340), y=-120, z=OPEN_H),
        *HOOD_DARK,
    )

    shutter_leaf = build_shutter()
    s3d.joint(
        "shutter_raise",
        shutter_leaf,
        on=s3d.bbox(lintel, "-Z"),
        kind="prismatic",
        axis="Z",
        range=(0, 2000),
    )

    return s3d.assembly(
        "wall_garage_rollup",
        panel_left,
        panel_right,
        lintel,
        hood_box,
        shutter_leaf,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_garage_rollup_3x3.glb")
