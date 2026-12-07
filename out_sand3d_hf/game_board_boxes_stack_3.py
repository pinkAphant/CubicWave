"""Stack of 3 chunky rectangular family board game boxes (410x280x186mm)."""
import sand3d as s3d

CRIMSON = ("plastic", "#C6362E")
NAVY = ("plastic", "#284E8A")
GOLD = ("plastic", "#DFA934")


def build():
    # Bottom wide box: crimson 410 x 278 x 64 at z=0..64
    b1_base = s3d.at(
        s3d.material(s3d.box("box_crimson_base", 402, 270, 50), *CRIMSON),
        x=0,
        y=0,
        z=0,
    )
    b1_lid = s3d.at(
        s3d.material(s3d.box("box_crimson_lid", 410, 278, 16), *CRIMSON),
        x=0,
        y=0,
        z=48,
    )

    # Middle box: royal navy 380 x 260 x 62 at z=64..126, yaw +3 deg
    b2_base = s3d.at(
        s3d.material(s3d.box("box_navy_base", 372, 252, 48), *NAVY),
        x=0,
        y=0,
        z=64,
        rz=3,
    )
    b2_lid = s3d.at(
        s3d.material(s3d.box("box_navy_lid", 380, 260, 16), *NAVY),
        x=0,
        y=0,
        z=110,
        rz=3,
    )

    # Top box: mustard gold 340 x 250 x 60 at z=126..186, yaw -4 deg
    b3_base = s3d.at(
        s3d.material(s3d.box("box_gold_base", 332, 242, 46), *GOLD),
        x=0,
        y=0,
        z=126,
        rz=-4,
    )
    b3_lid = s3d.at(
        s3d.material(s3d.box("box_gold_lid", 340, 250, 16), *GOLD),
        x=0,
        y=0,
        z=170,
        rz=-4,
    )

    return s3d.assembly(
        "game_board_boxes_stack_3",
        b1_base,
        b1_lid,
        b2_base,
        b2_lid,
        b3_base,
        b3_lid,
    )
