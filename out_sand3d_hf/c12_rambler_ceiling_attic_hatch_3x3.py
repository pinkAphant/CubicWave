"""C12 3000x3000x200 mm interior ceiling cassette with attic access hatch seated at z=0.

Separate matte white `ceramic` (#f2f0ea) ceiling frame slabs leaving a genuine clear
700x1200 mm center attic cutout framed in `birch` (#f6f4ee) trim, plus a real flush
hinged `birch` drop-down access hatch panel with brass pull ring (`s3d.joint('attic_hatch_hinge', hatch_panel, kind='revolute', axis='X', range=(-95, 0))`).
"""
import sand3d as s3d

W, D, T = 3000, 3000, 200
OW, OD = 700, 1200             # attic opening, centred
OWB, ODB = 740, 1240           # attic opening + border, centred
PINE = ("birch", "#f6f4ee")
STEEL = ("steel", "#7a7d80")
BRASS = ("brass", "#c9a24a")

PIECE_META = {"mass_kg": {"attic_hatch_hinge": 18.0}}


def build(w=W, d=D, t=T):
    # four border slabs around the attic opening (four colliders, so the hole stays open to physics)
    bw = (w - OW) / 2
    bd = (d - OD) / 2
    back = s3d.at(s3d.box("ceiling_back", w, bd, t), y=-(d / 2 - bd / 2))
    front = s3d.at(s3d.box("ceiling_front", w, bd, t), y=+(d / 2 - bd / 2))
    left = s3d.at(s3d.box("ceiling_left", bw, d, t), x=-(w / 2 - bw / 2))
    right = s3d.at(s3d.box("ceiling_right", bw, d, t), x=+(w / 2 - bw / 2))
    # attic opening + border, centred
    attic = s3d.at(s3d.box("attic_cut", OWB, ODB, t + 20), z=-10)
    deck = s3d.cut(s3d.join(back, front, left, right), attic)
    # attic opening frame in the opening's face
    frame = s3d.material(s3d.at(s3d.box("attic_frame", OWB, 40, 40), y=-580, z=140), *PINE)
    frame = s3d.join(frame, s3d.material(s3d.at(s3d.box("frame_r", 40, ODB, 40),
                                                x=+330, y=-580, z=140), *PINE))
    frame = s3d.join(frame, s3d.material(s3d.at(s3d.box("frame_l", 40, ODB, 40),
                                                x=-330, y=-580, z=140), *PINE))
    frame = s3d.join(frame, s3d.material(s3d.at(s3d.box("frame_t", OWB, ODB, 40),
                                                y=-580, z=180), *PINE))
    # drop-down access hatch panel: one part, one named joint, swing on the frame's inner top edge
    panel = s3d.material(s3d.at(s3d.box("attic_hatch_panel", OW, ODB, 26), y=-580, z=164), *PINE)
    pull = s3d.material(s3d.at(s3d.box("pull", 80, 24, 24), x=200, y=-640, z=170), *BRASS)
    panel = s3d.join(panel, pull)
    s3d.joint("attic_hatch_hinge", panel, on=s3d.bbox(frame, "+Y+Z"), axis="X", range=(-95, 0))
    return s3d.assembly("c12_rambler_ceiling_attic_hatch_3x3", deck, frame, panel)
