"""C12 3000x240x3000 mm mid-century rambler high-sill horizontal gliding window wall seated at z=0: sage pine piers/sill/lintel framing a wide 1800x1050 mm opening at z=1200..2250, dark aluminium track casing, fixed left glazed panel, and a real horizontally sliding right glazed sash (s3d.joint('horiz_sash_slide', slider_sash, kind='prismatic', axis='X', range=(-820, 0)))."""
import sand3d as s3d

W, T, H = 3000, 240, 3000
OW, OH, OZ = 1800, 1050, 1200       # clear opening
FJ = 50                             # track frame width

PINE = ("pine", "#95a193")
ALU = ("aluminium", "#353a41")
GLASS = ("glass", "#9ed0ec")


def glazed_sash(name, w, h, z0):
    r = 45
    frame = s3d.material(s3d.join(
        s3d.at(s3d.box(name + "_rail", w, 34, r), z=z0),
        s3d.at(s3d.box(name + "_rail", w, 34, r), z=z0 + h - r),
        s3d.at(s3d.box(name + "_stile", r, 34, h - 2 * r), x=-(w / 2 - r / 2),
               z=z0 + r),
        s3d.at(s3d.box(name + "_stile", r, 34, h - 2 * r), x=w / 2 - r / 2,
               z=z0 + r)), *ALU)
    pane = s3d.material(s3d.at(s3d.box(name + "_pane", w - 2 * r, 12, h - 2 * r),
                                z=z0 + r), *GLASS, opacity=0.5)
    return frame, pane


def build():
    pier_w = (W - OW) / 2
    piers = [s3d.material(s3d.at(s3d.box("slider_pier", pier_w, T, H),
                                  x=sx * (W / 2 - pier_w / 2), z=0), *PINE)
             for sx in (-1, 1)]
    sill_wall = s3d.material(s3d.at(s3d.box("slider_sill_wall", OW, T, OZ), z=0), *PINE)
    lintel = s3d.material(s3d.at(s3d.box("slider_lintel", OW, T, H - OZ - OH),
                                  z=OZ + OH), *PINE)

    # dark aluminium track casing lining the opening
    jambs = [s3d.material(s3d.at(s3d.box("track_jamb", FJ, T - 30, OH),
                                  x=sx * (OW / 2 - FJ / 2), z=OZ), *ALU)
             for sx in (-1, 1)]
    head_tr = s3d.material(s3d.at(s3d.box("track_head", OW - 2 * FJ, T - 30, FJ),
                                   z=OZ + OH - FJ), *ALU)
    sill_tr = s3d.material(s3d.at(s3d.box("track_sill", OW - 2 * FJ, T - 30, FJ),
                                   z=OZ), *ALU)

    sw, sh = (OW - 2 * FJ) / 2, OH - 2 * FJ      # 850 x 950 per sash
    sz = OZ + FJ
    fx = -(OW / 2 - FJ) + sw / 2                 # fixed left panel centre
    frame_f, pane_f = glazed_sash("fixed_panel", sw, sh, sz)
    fixed = s3d.at(s3d.group("fixed_panel", frame_f, pane_f), x=fx, y=20)

    sx0 = (OW / 2 - FJ) - sw / 2                 # sliding right sash centre
    frame_s, pane_s = glazed_sash("slider_sash", sw, sh, sz)
    pull = s3d.material(s3d.at(s3d.box("slider_pull", 24, 20, 140),
                                x=-(sw / 2 - 22), y=-27, z=sz + sh / 2 - 70), *ALU)
    slider_sash = s3d.at(s3d.group("slider_sash", frame_s, pane_s, pull), x=sx0, y=-20)
    s3d.joint("horiz_sash_slide", slider_sash, on=s3d.bbox(sill_tr, "-Y+Z"),
              kind="prismatic", axis="X", range=(-820, 0))
    return s3d.assembly("c12_win_wall_slider_horiz_3x3", *piers, sill_wall, lintel,
                        *jambs, head_tr, sill_tr, fixed, slider_sash)
