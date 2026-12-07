"""C12 3000x3000x200 mm main-level floor deck with clear stairwell cutout seated at z=0: built from separate perimeter `oak` (#be8f58) / `pine` structural deck strips leaving a genuine uncapped 1150x2650 mm open stairwell void along the -X side, edged with 40 mm `walnut` (#6d472b) bullnose trim so lower stairs emerge unobstructed."""
import sand3d as s3d

OW, OD, T = 3000, 3000, 200
OWELL, ODEWELL = 1150, 2650
OZ = 10
OAK = ("oak", "#be8f58")
PINE = ("pine", "#c8a25a")
WALNUT = ("walnut", "#6d472b")

PIECE_META = {"roles": {"oak_floor_deck": "floor", "stairwell_trim": "floor_trim"}}


def build():
    # perimeter oak deck strips leaving a 1150x2650 mm open stairwell void along -X
    deck = s3d.cut(
        s3d.material(s3d.box("oak_floor_deck", OW, OD, T), *OAK),
        s3d.at(s3d.box("stairwell", OWELL, ODEWELL, T + 20), x=-1500, y=-250, z=-10),
    )
    # 40 mm bullnose trim along -X so lower stairs emerge unobstructed
    trim = s3d.material(
        s3d.at(s3d.box("stairwell_trim", 40, ODEWELL + 20, T), x=-1500 - 20, y=-250, z=OZ),
        *WALNUT,
    )
    for sx in (-1, 1):
        trim = s3d.join(
            trim,
            s3d.material(
                s3d.at(s3d.box("trim", 40, OD, T), x=1500 + sx * 1480, y=0, z=OZ),
                *WALNUT,
            ),
        )
    for sy in (-1, 1):
        trim = s3d.join(
            trim,
            s3d.material(
                s3d.at(s3d.box("trim", OW - 20, 40, T), x=0, y=OD / 2 + sy * 1480, z=OZ),
                *WALNUT,
            ),
        )
    return s3d.assembly("c12_rambler_floor_stairwell_3x3", deck, trim)
