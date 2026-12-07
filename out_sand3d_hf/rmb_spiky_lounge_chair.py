"""Mid-century tropical lounge chair with walnut frame, crimson velvet cushions, and gold-tipped rambutan bolsters."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3822")
VELVET = ("velvet", "#A81C38")
BRASS = ("brass", "#D4AC42")

W, D = 760, 740
LEG_H = 260
FRAME_H = 60
SEAT_H = 110
BACK_H = 440


def build():
    parts = []
    # Four walnut legs seated on brass ferrules at z=0
    with s3d.facets(12):
        for i, (lx, ly) in enumerate([(-310, -290), (310, -290), (-310, 290), (310, 290)]):
            foot = s3d.at(
                s3d.material(s3d.cylinder(f"brass_ferrule_{i}", 54, 36), *BRASS),
                x=lx,
                y=ly,
                z=0,
            )
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"chair_leg_{i}", 48, LEG_H - 36), *WALNUT),
                x=lx,
                y=ly,
                z=36,
            )
            parts.extend([foot, leg])

    # Walnut seat base frame
    frame = s3d.at(
        s3d.material(s3d.box("seat_frame", W, D, FRAME_H), *WALNUT),
        z=LEG_H,
    )
    parts.append(frame)

    # Crimson velvet seat cushion (8mm clear of arm posts)
    seat = s3d.at(
        s3d.material(s3d.box("velvet_seat_cushion", W - 144, D - 100, SEAT_H), *VELVET),
        x=0,
        y=-30,
        z=LEG_H + FRAME_H,
    )
    parts.append(seat)

    # Left & right walnut armrests
    for side, sx in [("left", -(W // 2 - 36)), ("right", W // 2 - 36)]:
        arm_post_f = s3d.at(
            s3d.material(s3d.box(f"arm_post_f_{side}", 56, 56, 220), *WALNUT),
            x=sx,
            y=-240,
            z=LEG_H + FRAME_H,
        )
        arm_post_b = s3d.at(
            s3d.material(s3d.box(f"arm_post_b_{side}", 56, 56, 220), *WALNUT),
            x=sx,
            y=240,
            z=LEG_H + FRAME_H,
        )
        arm_rail = s3d.at(
            s3d.material(s3d.box(f"arm_rail_{side}", 72, 600, 44), *WALNUT),
            x=sx,
            y=0,
            z=LEG_H + FRAME_H + 220,
        )
        parts.extend([arm_post_f, arm_post_b, arm_rail])

    # Backrest frame + velvet back cushion
    back_frame = s3d.at(
        s3d.material(s3d.box("backrest_frame", W - 144, 54, BACK_H), *WALNUT),
        x=0,
        y=D // 2 - 54,
        z=LEG_H + FRAME_H,
    )
    back_cushion = s3d.at(
        s3d.material(s3d.box("velvet_back_cushion", W - 160, 110, BACK_H - 40), *VELVET),
        x=0,
        y=D // 2 - 54 - 82,
        z=LEG_H + FRAME_H + 20,
    )
    parts.extend([back_frame, back_cushion])

    # Signature rambutan-inspired spiked brass finials along top crest of backrest
    with s3d.facets(8):
        for idx, fx in enumerate([-220, -110, 0, 110, 220]):
            finial = s3d.at(
                s3d.material(s3d.cone(f"crest_spike_{idx}", 34, 68, d2=12), *BRASS),
                x=fx,
                y=D // 2 - 54,
                z=LEG_H + FRAME_H + BACK_H,
            )
            parts.append(finial)

    return s3d.assembly("rmb_spiky_lounge_chair", *parts)
