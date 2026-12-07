"""Oversized shelf-statement bright-yellow rubber duck wearing wayfarer sunglasses."""
import sand3d as s3d

YELLOW = ("glossy_plastic", "#F7CF2E")
ORANGE = ("glossy_plastic", "#F07824")
BLACK = ("glossy_plastic", "#1D2025")


def build():
    with s3d.facets(12):
        # Plump flat-bottomed body seated at z=0
        body_raw = s3d.at(
            s3d.material(s3d.sphere("duck_body", 156), *YELLOW),
            y=18,
            z=-14,
        )
        floor_cutter = s3d.at(s3d.box("floor_cut", 260, 280, 70), y=18, z=-70)
        body = s3d.cut(body_raw, floor_cutter)

        # Upturned wedge tail (reaches y=+120)
        tail = s3d.at(
            s3d.material(s3d.wedge("duck_tail", 66, 56, 60, top=14), *YELLOW),
            y=92,
            z=52,
            rz=180,
        )

        # Sculpted side wings (spanning x=-100..+100 = 200 mm)
        left_wing = s3d.at(
            s3d.material(s3d.cylinder("left_wing", 76, 30), *YELLOW),
            x=-100,
            y=20,
            z=38,
            ry=90,
        )
        right_wing = s3d.at(
            s3d.material(s3d.cylinder("right_wing", 76, 30), *YELLOW),
            x=70,
            y=20,
            z=38,
            ry=90,
        )

        # Round head
        head = s3d.at(
            s3d.material(s3d.sphere("duck_head", 118), *YELLOW),
            y=-28,
            z=106,
        )

        # Flat orange duck bill (reaches y=-120 -> total Y = 240 mm)
        bill = s3d.at(
            s3d.material(s3d.cylinder("duck_bill", 64, 52), *ORANGE),
            y=-68,
            z=136,
            rx=90,
        )

    # Chunky black wayfarer sunglasses resting across the bill bridge
    lens_l = s3d.at(
        s3d.material(s3d.box("sunglasses_lens_l", 44, 12, 32), *BLACK),
        x=-29,
        y=-86,
        z=154,
    )
    lens_r = s3d.at(
        s3d.material(s3d.box("sunglasses_lens_r", 44, 12, 32), *BLACK),
        x=29,
        y=-86,
        z=154,
    )
    bridge = s3d.at(
        s3d.material(s3d.box("sunglasses_bridge", 20, 12, 12), *BLACK),
        y=-86,
        z=166,
    )
    arm_l = s3d.at(
        s3d.material(s3d.box("sunglasses_arm_l", 10, 74, 12), *BLACK),
        x=-52,
        y=-49,
        z=166,
    )
    arm_r = s3d.at(
        s3d.material(s3d.box("sunglasses_arm_r", 10, 74, 12), *BLACK),
        x=52,
        y=-49,
        z=166,
    )

    return s3d.assembly(
        "decor_rubber_duck_giant",
        body,
        tail,
        left_wing,
        right_wing,
        head,
        bill,
        lens_l,
        lens_r,
        bridge,
        arm_l,
        arm_r,
    )
