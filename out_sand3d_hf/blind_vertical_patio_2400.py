"""blind_vertical_patio_2400 — full-height patio sliding-door vertical blinds.

2420x120x2140mm, wall back at +Y, room face at -Y, hem clears floor by 20mm.
White aluminium headrail with decorative snap valance (top board + front fascia
+ side caps, 2420x95x80mm at z=2060..2140, aluminium #EFF1F2) and pull-wand
baton on a connector arm; 22 overlapping vertical slats (each 100x12x2040mm,
plastic #EDEAE2) linked as one moving bank gliding sideways via
s3d.joint('slats_slide', ...) axis X range (0, 1680).
"""
import sand3d as s3d

W, T, H = 2420, 120, 2140
ALU = ("aluminium", "#EFF1F2")
SLAT = ("plastic", "#EDEAE2")

N_SLATS = 22
SLAT_W = 100
SLAT_H = 2040
PITCH = 108


def build():
    # snap valance: open-bottom box (top board + front fascia + side caps)
    valance_top = s3d.material(
        s3d.at(s3d.box("valance_top_board", W, 94, 16), z=H - 16), *ALU
    )
    fascia = s3d.material(
        s3d.at(s3d.box("valance_front_fascia", W - 24, 12, 76), y=-(95 / 2 - 6),
               z=H - 80), *ALU
    )
    cap_l = s3d.material(
        s3d.at(s3d.box("valance_side_cap_l", 12, 80, 68), x=-(W / 2 - 22),
               y=6, z=H - 76), *ALU
    )
    cap_r = s3d.material(
        s3d.at(s3d.box("valance_side_cap_r", 12, 80, 68), x=(W / 2 - 22),
               y=6, z=H - 76), *ALU
    )

    headrail = s3d.material(
        s3d.at(s3d.box("headrail_track", W - 10, 52, 70), y=14, z=H - 80), *ALU
    )

    slats = []
    x0 = -(N_SLATS - 1) * PITCH / 2
    for i in range(N_SLATS):
        yc = -9 + (i % 3) * 9
        slats.append(s3d.material(
            s3d.at(s3d.box("slat_%02d" % (i + 1), 116, 12, SLAT_H),
                   x=x0 + i * PITCH, y=yc, z=20 + (i % 4) * 5),
            *SLAT,
        ))
    bank = s3d.group("slats_bank", *slats)

    # pull wand: connector arm from the slat bank out to the hanging baton
    arm = s3d.material(
        s3d.at(s3d.cylinder("wand_connector_arm", 12, 75), x=W / 2 - 160,
               y=-64, z=700, rx=-90),
        *ALU
    )
    wand = s3d.material(
        s3d.at(s3d.cylinder("pull_wand_baton", 16, 1500), x=W / 2 - 160,
               y=-60, z=0), *ALU
    )
    grip = s3d.material(
        s3d.at(s3d.cylinder("wand_grip", 24, 180), x=W / 2 - 160, y=-60, z=10),
        *ALU
    )

    s3d.joint("slats_slide", bank, on=s3d.bbox(headrail, "-Z"),
              kind="prismatic", axis="X", range=(0, 1680))

    return s3d.assembly("blind_vertical_patio_2400", valance_top, fascia,
                        cap_l, cap_r, headrail, bank, arm, wand, grip)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/blind_vertical_patio_2400.glb")
