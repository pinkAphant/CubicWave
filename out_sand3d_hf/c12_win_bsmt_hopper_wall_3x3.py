"""C12 3000x250x3000 mm poured concrete basement wall with high cellar utility window seated at z=0: separate piers/sill/lintel framing a clear 900x480 mm aperture at z=2250..2730, aluminium perimeter frame, and a real bottom-hinged inward-tilting glazed hopper sash (s3d.joint('bsmt_hopper_hinge', hopper_sash, kind='revolute', axis='X', range=(0, 45)))."""
import sand3d as s3d

W, T, H = 3000, 250, 3000
OW, OH, OZ = 900, 480, 2250         # clear aperture

CONCRETE = ("concrete", "#848582")
ALU = ("aluminium", "#9fa6ae")
GLASS = ("glass", "#a4d5f0")


def build():
    pier_w = (W - OW) / 2
    piers = [s3d.material(s3d.at(s3d.box("basement_pier", pier_w, T, H),
                                  x=sx * (W / 2 - pier_w / 2), z=0), *CONCRETE)
             for sx in (-1, 1)]
    sill_wall = s3d.material(s3d.at(s3d.box("aperture_sill_wall", OW, T, OZ), z=0),
                             *CONCRETE)
    lintel = s3d.material(s3d.at(s3d.box("aperture_lintel", OW, T, H - OZ - OH),
                                  z=OZ + OH), *CONCRETE)

    # aluminium perimeter frame inside the aperture
    fj = 40
    frame = [s3d.material(s3d.at(s3d.box("frame_jamb", fj, T - 20, OH),
                                  x=sx * (OW / 2 - fj / 2), z=OZ), *ALU)
             for sx in (-1, 1)]
    frame.append(s3d.material(s3d.at(s3d.box("frame_head", OW - 2 * fj, T - 20, fj),
                                      z=OZ + OH - fj), *ALU))
    frame_sill = s3d.material(s3d.at(s3d.box("frame_sill", OW - 2 * fj, T - 20, fj),
                                      z=OZ), *ALU)
    frame.append(frame_sill)

    # bottom-hinged hopper sash: aluminium rails + glazing, pivot at its bottom edge
    sw, sh = OW - 2 * fj, OH - 2 * fj     # 820 x 400
    sz = OZ + fj
    rails = [s3d.at(s3d.box("sash_rail", sw, 34, 40), z=sz),
             s3d.at(s3d.box("sash_rail", sw, 34, 40), z=sz + sh - 40)]
    stiles = [s3d.at(s3d.box("sash_stile", 40, 34, sh - 80), x=sx * (sw / 2 - 20),
                      z=sz + 40) for sx in (-1, 1)]
    pane = s3d.material(s3d.at(s3d.box("hopper_pane", sw - 80, 12, sh - 80),
                                 z=sz + 40), *GLASS, opacity=0.5)
    sash_frame = s3d.material(s3d.join(rails[0], rails[1], stiles[0], stiles[1]), *ALU)
    hopper_sash = s3d.group("hopper_sash", sash_frame, pane)
    s3d.joint("bsmt_hopper_hinge", hopper_sash, on=s3d.bbox(frame_sill, "+Y-Z"),
              kind="revolute", axis="X", range=(0, 45))
    return s3d.assembly("c12_win_bsmt_hopper_wall_3x3", *piers, sill_wall, lintel,
                        *frame, hopper_sash)
