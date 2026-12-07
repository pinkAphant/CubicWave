"""High tavern walnut and leather bar stool with backrest and brass kick-plate."""
import sand3d as s3d

WALNUT = ("walnut", "#5B3822")
LEATHER = ("leather", "#8C4A28")
BRASS = ("brass", "#D4A446")


def build():
    parts = []
    # Four walnut legs at z=0..680 (cleanly underneath seat_frame)
    for lx in (-208, 208):
        for ly in (-218, 218):
            leg = s3d.at(
                s3d.material(s3d.box(f"stool_leg_{lx}_{ly}", 44, 44, 680), *WALNUT),
                x=lx,
                y=ly,
                z=0,
            )
            parts.append(leg)

    # Square stretchers at z=210..240
    st_f = s3d.at(s3d.material(s3d.box("stool_stretcher_front", 372, 28, 30), *WALNUT), y=-218, z=210)
    st_b = s3d.at(s3d.material(s3d.box("stool_stretcher_back", 372, 28, 30), *WALNUT), y=218, z=210)
    st_l = s3d.at(s3d.material(s3d.box("stool_stretcher_left", 28, 392, 30), *WALNUT), x=-208, z=210)
    st_r = s3d.at(s3d.material(s3d.box("stool_stretcher_right", 28, 392, 30), *WALNUT), x=208, z=210)
    # Brass front kick-plate strip atop front stretcher
    kick_plate = s3d.at(
        s3d.material(s3d.box("stool_brass_kickplate", 372, 34, 12), *BRASS),
        y=-218,
        z=240,
    )
    parts.extend([st_f, st_b, st_l, st_r, kick_plate])

    # Seat base frame (z=680..720) + padded cognac leather seat cushion (z=720..780)
    seat_frame = s3d.at(
        s3d.material(s3d.box("stool_seat_frame", 460, 480, 40), *WALNUT),
        z=680,
    )
    seat_cushion = s3d.at(
        s3d.material(s3d.box("stool_leather_cushion", 440, 420, 60), *LEATHER),
        y=-24,
        z=720,
    )
    parts.extend([seat_frame, seat_cushion])

    # Walnut backrest uprights + curved leather lumbar pad rising to z=1040
    for side, lx in [("left", -208), ("right", 208)]:
        upright = s3d.at(
            s3d.material(s3d.box(f"stool_back_post_{side}", 40, 40, 320), *WALNUT),
            x=lx,
            y=218,
            z=720,
        )
        parts.append(upright)

    lumbar_pad = s3d.at(
        s3d.material(s3d.box("stool_lumbar_pad", 420, 48, 140), *LEATHER),
        y=200,
        z=890,
    )
    parts.append(lumbar_pad)

    return s3d.assembly("bar_pub_stool_backrest", *parts)
