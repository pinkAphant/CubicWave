"""Metric 1200x260x1100 mm code-compliant basement egress casement window insert seated at z=0: 100 mm deep white plastic thermal perimeter frame leaving a clear 1040x940 mm escape opening, and a single full-size outward-swinging glazed casement leaf with chrome crank latch hinged via s3d.joint('egress_casement_hinge', egress_leaf, kind='revolute', axis='Z', range=(-95, 0))."""
import sand3d as s3d

W, T, H = 1200, 260, 1100
FJ = 80                             # perimeter frame width
OW, OH = W - 2 * FJ, H - 2 * FJ     # 1040 x 940 clear escape opening

PLASTIC = ("plastic", "#f1f0ec")
GLASS = ("glass", "#a4d5f0")
CHROME = ("chrome", "#c8ccd2")


def build():
    jamb_l = s3d.material(s3d.at(s3d.box("egress_jamb_l", FJ, T, H),
                                  x=-(W / 2 - FJ / 2), z=0), *PLASTIC)
    jamb_r = s3d.material(s3d.at(s3d.box("egress_jamb_r", FJ, T, H),
                                  x=W / 2 - FJ / 2, z=0), *PLASTIC)
    head = s3d.material(s3d.at(s3d.box("egress_head", OW, T, FJ), z=H - FJ), *PLASTIC)
    sill = s3d.material(s3d.at(s3d.box("egress_sill", OW, T, FJ), z=0), *PLASTIC)

    # full-size casement leaf filling the escape opening
    lw, lh, lz = OW - 20, OH - 20, FJ + 10
    r = 55
    frame = s3d.material(s3d.join(
        s3d.at(s3d.box("egress_leaf_rail", lw, 60, r), z=lz),
        s3d.at(s3d.box("egress_leaf_rail", lw, 60, r), z=lz + lh - r),
        s3d.at(s3d.box("egress_leaf_stile", r, 60, lh - 2 * r), x=-(lw / 2 - r / 2),
               z=lz + r),
        s3d.at(s3d.box("egress_leaf_stile", r, 60, lh - 2 * r), x=lw / 2 - r / 2,
               z=lz + r)), *PLASTIC)
    pane = s3d.material(s3d.at(s3d.box("egress_pane", lw - 2 * r, 16, lh - 2 * r),
                                 z=lz + r), *GLASS, opacity=0.5)
    crank = s3d.material(s3d.at(s3d.box("egress_crank_base", 45, 26, 100),
                                 x=lw / 2 - r / 2, y=-43, z=lz + lh / 2 - 130),
                         *CHROME)
    crank_arm = s3d.material(s3d.at(s3d.box("egress_crank_arm", 18, 60, 18),
                                     x=lw / 2 - r / 2, y=-70, z=lz + lh / 2 - 60),
                             *CHROME)
    egress_leaf = s3d.group("egress_leaf", frame, pane, crank, crank_arm)
    s3d.joint("egress_casement_hinge", egress_leaf, on=s3d.bbox(jamb_l, "+Y+Z"),
              kind="revolute", axis="Z", range=(-95, 0))
    return s3d.assembly("egress_casement_win_1200", jamb_l, jamb_r, head, sill,
                        egress_leaf)
