"""smash_box_cardboard_crushed_stack: askew alley stack of three taped cardboard boxes at z=0 (760x620x820mm).

Bottom wide box (752x612x320), a slightly crooked middle box (620x480x280 rotated 14 deg at z=320), and a small sagging top carton (480x380x220 rotated -19 deg at z=600), with crisp packing-tape seam strips and shipping labels; every box seated flush on the one below.
"""
import sand3d as s3d

KRAFT = ("birch", "#C9A876")
KRAFT_MID = ("pine", "#B9905E")
KRAFT_TOP = ("birch", "#C19A6B")
TAPE = ("plastic", "#D8D2C4")
LABEL = ("plastic", "#F2F0E8")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "smash_box_cardboard_crushed_stack",
    "mass_kg": {"smash_box_cardboard_crushed_stack": 8.0},
    "root_extras": {"propRole": "smashable_box", "socketType": "prop", "contactDots": []},
}


def build():
    bottom = s3d.material(s3d.box("box_bottom", 752, 612, 320), *KRAFT)
    s3d.at(bottom, z=0)
    middle = s3d.material(s3d.box("box_middle", 620, 480, 280), *KRAFT_MID)
    s3d.at(middle, z=320, rz=14)
    top = s3d.material(s3d.box("box_top", 480, 380, 220), *KRAFT_TOP)
    s3d.at(top, z=600, rz=-19)

    tape_l = s3d.material(s3d.box("tape_seam_l", 10, 60, 312), *TAPE)
    s3d.at(tape_l, x=-375, z=4)
    tape_r = s3d.material(s3d.box("tape_seam_r", 10, 60, 312), *TAPE)
    s3d.at(tape_r, x=375, z=4)
    tape_mid = s3d.material(s3d.box("tape_seam_mid", 60, 10, 272), *TAPE)
    s3d.at(tape_mid, x=-58, y=-264, z=324, rz=14)

    label_bot = s3d.material(s3d.box("ship_label_bottom", 170, 12, 120), *LABEL)
    s3d.at(label_bot, x=120, y=-306, z=100)
    label_mid = s3d.material(s3d.box("ship_label_mid", 150, 12, 110), *LABEL)
    s3d.at(label_mid, x=136, y=-215, z=400, rz=14)

    return s3d.assembly(
        "smash_box_cardboard_crushed_stack",
        bottom, middle, top, tape_l, tape_r, tape_mid, label_bot, label_mid)
