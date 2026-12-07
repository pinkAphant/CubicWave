"""C12 floor with ladder/stair hatch: 3000 x 3000 x 200 deck, hinged trapdoor.

The deck is four border slabs around a 900 x 1300 through opening (four
colliders, so the hole stays open to physics), a steel hinge bar seated flush
along the opening's front edge, and a planked pine trapdoor leaf as its own
body: joint hatch_hinge, a world-X flip hinge on the front border's top-inner
edge, range 0..90 — the leaf swings up and stands over the opening. Leaf mass
is overridden to 18 kg in PIECE_META.
"""
import sand3d as s3d

W, T = 3000, 200
OW, OD = 900, 1300            # opening, centred
LEAF_W, LEAF_L, LEAF_T = 880, 1290, 60
PINE = ("pine", "#b08a5a")
STEEL = ("steel", "#6a6f75")

PIECE_META = {"mass_kg": {"hatch_hinge": 18.0}}


def border(name, w, d, grooves=(-300, 0, 300)):
    """One deck border slab: chamfered rim, plank grooves on top."""
    b = s3d.material(s3d.box(name, w, d, T), *PINE)
    s3d.chamfer(b, 12, "top side")
    tools = [s3d.at(s3d.box("groove", w + 100, 8, 15), y=g, z=T - 10) for g in grooves]
    return s3d.cut(b, *tools)


def leaf():
    """Planked trapdoor: five alternating planks, two straps, finger pull.
    Left unmaterialled like the shipped door/window leaves — the exporter reads
    moving-body mass and material from the body root, which carries no tag."""
    part = None
    for i in range(5):
        z = 200 - LEAF_T if i % 2 == 0 else 200 - LEAF_T + 4
        p = s3d.at(s3d.box("leaf" if part is None else "leaf_plank",
                           LEAF_W / 5, LEAF_L, LEAF_T - (4 if i % 2 else 0)),
                   x=-LEAF_W / 2 + LEAF_W / 10 * (2 * i + 1), y=-5, z=z)
        part = p if part is None else s3d.join(part, p)
    for y in (-500, 400):
        part = s3d.join(part, s3d.at(s3d.box("strap", 900, 70, LEAF_T),
                                     y=y, z=200 - LEAF_T))
    part = s3d.cut(part, s3d.at(s3d.box("pull_recess", 160, 60, 26), x=300, y=560, z=174))
    part = s3d.join(part, s3d.at(s3d.box("pull", 120, 40, 18), x=300, y=560, z=182))
    return part


def build():
    bw = (W - OW) / 2                     # 1050 side borders
    bd = (W - OD) / 2                     # 850 front/back borders
    front = s3d.at(border("border_front", W, bd), y=-(W / 2 - bd / 2))
    back = s3d.at(border("border_back", W, bd), y=W / 2 - bd / 2)
    left = s3d.at(border("border_left", bw, OD, (-325, 0, 325)), x=-(W / 2 - bw / 2))
    right = s3d.at(border("border_right", bw, OD, (-325, 0, 325)), x=W / 2 - bw / 2)
    # hinge bar: recessed flush into the front border top, knuckle over the opening
    front = s3d.cut(front, s3d.at(s3d.box("bar_recess", 920, 44, 44), y=-672, z=160))
    bar = s3d.material(s3d.at(s3d.box("hinge_bar", 900, 60, 40), y=-660, z=160), *STEEL)
    door = leaf()
    s3d.joint("hatch_hinge", door, on=s3d.bbox(front, "+Y+Z"), axis="X", range=(0, 90))
    return s3d.assembly("floor_frame_hatch", front, back, left, right, bar, door)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/floor_hatch_3x3.glb")
