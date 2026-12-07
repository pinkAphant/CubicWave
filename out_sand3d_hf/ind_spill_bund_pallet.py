"""Bright yellow 4-drum hazardous spill-containment bund pallet (1320x1320x320mm)."""
import sand3d as s3d

YELLOW = ("plastic", "#E8BC1E")
BLACK = ("plastic", "#24282C")


def build():
    # Chamfered safety-yellow containment sump tub hollowed at top with forklift pockets
    tub_outer = s3d.chamfer(s3d.box("bund_sump_outer", 1320, 1320, 286), 8)
    sump_cut = s3d.at(s3d.box("bund_sump_cavity", 1200, 1200, 246), x=0, y=0, z=48)
    pocket_l = s3d.at(s3d.box("fork_pocket_l", 220, 1360, 90), x=-340, y=0, z=40)
    pocket_r = s3d.at(s3d.box("fork_pocket_r", 220, 1360, 90), x=340, y=0, z=40)
    tub = s3d.at(s3d.material(s3d.cut(tub_outer, sump_cut, pocket_l, pocket_r), *YELLOW), x=0, y=0, z=0)

    # Two ribbed matte-black slatted floor deck grating panels (z=280..320)
    parts = [tub]
    for side, px in [("l", -305), ("r", 305)]:
        frame_f = s3d.at(s3d.material(s3d.box(f"grate_frame_f_{side}", 590, 30, 40), *BLACK), x=px, y=-585, z=280)
        frame_b = s3d.at(s3d.material(s3d.box(f"grate_frame_b_{side}", 590, 30, 40), *BLACK), x=px, y=585, z=280)
        frame_l = s3d.at(s3d.material(s3d.box(f"grate_frame_l_{side}", 30, 1140, 40), *BLACK), x=px - 280, y=0, z=280)
        frame_r = s3d.at(s3d.material(s3d.box(f"grate_frame_r_{side}", 30, 1140, 40), *BLACK), x=px + 280, y=0, z=280)
        parts.extend([frame_f, frame_b, frame_l, frame_r])
        for j in range(6):
            sy = -460 + j * 184
            slat = s3d.at(s3d.material(s3d.box(f"grate_slat_{side}_{j}", 530, 56, 36), *BLACK), x=px, y=sy, z=284)
            parts.append(slat)

    return s3d.assembly("ind_spill_bund_pallet", *parts)
