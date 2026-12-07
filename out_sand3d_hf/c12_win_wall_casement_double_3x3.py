"""C12 3000x240x3000 mm residential twin-casement front window wall seated at z=0: sage pine wall framing a clear 1400x1400 mm aperture at z=900..2300, birch trim and sill, and twin outward-swinging 4-lite glazed casement leaves with brass crank handles hinged via s3d.joint('casement_l_hinge'/'casement_r_hinge', axis='Z')."""
import sand3d as s3d

W, T, H = 3000, 240, 3000
OW, OH, OZ = 1400, 1400, 900        # clear aperture
CJ = 60                             # trim jamb width

PINE = ("pine", "#95a193")
BIRCH = ("birch", "#f4f2ec")
GLASS = ("glass", "#9ed0ec")
BRASS = ("brass", "#c9a24b")


def casement_leaf(name, w, h, z0, handle_side):
    """4-lite birch casement leaf with glazing and a brass crank handle."""
    r = 50
    parts = [s3d.at(s3d.box(name + "_rail", w, 40, r), z=z0),
             s3d.at(s3d.box(name + "_rail", w, 40, r), z=z0 + h - r),
             s3d.at(s3d.box(name + "_stile", r, 40, h - 2 * r), x=-(w / 2 - r / 2),
                    z=z0 + r),
             s3d.at(s3d.box(name + "_stile", r, 40, h - 2 * r), x=w / 2 - r / 2,
                    z=z0 + r),
             s3d.at(s3d.box(name + "_mid_rail", w - 2 * r, 40, 40), z=z0 + h / 2 - 20),
             s3d.at(s3d.box(name + "_mid_stile", 40, 40, h - 2 * r), z=z0 + r)]
    frame = s3d.material(s3d.join(*parts), *BIRCH)
    pane = s3d.material(s3d.at(s3d.box(name + "_pane", w - 2 * r, 12, h - 2 * r),
                                z=z0 + r), *GLASS, opacity=0.5)
    crank = s3d.material(s3d.at(s3d.box(name + "_crank_base", 40, 24, 90),
                                 x=handle_side * (w / 2 - r / 2), y=-32,
                                 z=z0 + h / 2 - 120), *BRASS)
    crank_arm = s3d.material(s3d.at(s3d.box(name + "_crank_arm", 16, 60, 16),
                                     x=handle_side * (w / 2 - r / 2), y=-56,
                                     z=z0 + h / 2 - 60), *BRASS)
    return s3d.group(name, frame, pane, crank, crank_arm)


def build():
    pier_w = (W - OW) / 2
    piers = [s3d.material(s3d.at(s3d.box("casement_pier", pier_w, T, H),
                                  x=sx * (W / 2 - pier_w / 2), z=0), *PINE)
             for sx in (-1, 1)]
    sill_wall = s3d.material(s3d.at(s3d.box("casement_sill_wall", OW, T, OZ), z=0),
                             *PINE)
    lintel = s3d.material(s3d.at(s3d.box("casement_lintel", OW, T, H - OZ - OH),
                                  z=OZ + OH), *PINE)

    jamb_l = s3d.material(s3d.at(s3d.box("trim_jamb_l", CJ, T, OH),
                                  x=-(OW / 2 - CJ / 2), z=OZ), *BIRCH)
    jamb_r = s3d.material(s3d.at(s3d.box("trim_jamb_r", CJ, T, OH),
                                  x=OW / 2 - CJ / 2, z=OZ), *BIRCH)
    head = s3d.material(s3d.at(s3d.box("trim_head", OW - 2 * CJ, T, CJ),
                                z=OZ + OH - CJ), *BIRCH)
    stool = s3d.material(s3d.at(s3d.box("trim_sill", OW - 2 * CJ, T, CJ),
                                 z=OZ), *BIRCH)

    lw, lh = (OW - 2 * CJ) / 2, OH - 2 * CJ      # 640 x 1280
    lz = OZ + CJ
    sash_l = s3d.at(casement_leaf("casement_l", lw, lh, lz, +1), x=-lw / 2)
    sash_r = s3d.at(casement_leaf("casement_r", lw, lh, lz, -1), x=lw / 2)
    s3d.joint("casement_l_hinge", sash_l, on=s3d.bbox(jamb_l, "+Y+Z"),
              kind="revolute", axis="Z", range=(-95, 0))
    s3d.joint("casement_r_hinge", sash_r, on=s3d.bbox(jamb_r, "+Y+Z"),
              kind="revolute", axis="Z", range=(0, 95))
    return s3d.assembly("c12_win_wall_casement_double_3x3", *piers, sill_wall,
                        lintel, jamb_l, jamb_r, head, stool, sash_l, sash_r)
