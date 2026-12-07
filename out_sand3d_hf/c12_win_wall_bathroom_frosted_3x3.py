"""C12 3000x240x3000 mm residential bathroom frosted-privacy exterior window wall seated at z=0: sage pine exterior with pale mint ceramic interior, framing a clear 720x940 mm opening at z=1380..2320, birch casing, fixed upper frosted sash, and a real vertically sliding lower frosted sash (s3d.joint('bath_sash_slide', bath_sash, kind='prismatic', axis='Z', range=(0, 390)))."""
import sand3d as s3d

W, T, H = 3000, 240, 3000
OW, OH, OZ = 720, 940, 1380         # clear opening
CJ = 50                             # casing jamb width

PINE = ("pine", "#95a193")
BIRCH = ("birch", "#f4f2ec")
CERAMIC = ("ceramic", "#e6eeea")
FROST = ("glass", "#cde4ef")


def build():
    pier_w = (W - OW) / 2
    piers = [s3d.material(s3d.at(s3d.box("bath_pier", pier_w, T, H),
                                  x=sx * (W / 2 - pier_w / 2), z=0), *PINE)
             for sx in (-1, 1)]
    sill_wall = s3d.material(s3d.at(s3d.box("bath_sill_wall", OW, T - 24, OZ), y=-12,
                                      z=0), *PINE)
    splash = s3d.material(s3d.at(s3d.box("bath_interior_tile", OW, 24, 1200),
                                  y=T / 2 - 12, z=120), *CERAMIC)
    lintel = s3d.material(s3d.at(s3d.box("bath_lintel", OW, T, H - OZ - OH),
                                  z=OZ + OH), *PINE)

    jambs = [s3d.material(s3d.at(s3d.box("bath_casing_jamb", CJ, T, OH),
                                  x=sx * (OW / 2 - CJ / 2), z=OZ), *BIRCH)
             for sx in (-1, 1)]
    head = s3d.material(s3d.at(s3d.box("bath_casing_head", OW - 2 * CJ, T, CJ),
                                z=OZ + OH - CJ), *BIRCH)
    stool = s3d.material(s3d.at(s3d.box("bath_casing_stool", OW - 2 * CJ, T, CJ),
                                 z=OZ), *BIRCH)

    cw = OW - 2 * CJ                     # 620 clear width
    # fixed upper frosted sash: z = 1870..2270
    up_frame = s3d.material(s3d.join(
        s3d.at(s3d.box("upper_sash_rail", cw, 34, 40), z=1870),
        s3d.at(s3d.box("upper_sash_rail", cw, 34, 40), z=2230),
        s3d.at(s3d.box("upper_sash_stile", 40, 34, 320), x=-(cw / 2 - 20), z=1910),
        s3d.at(s3d.box("upper_sash_stile", 40, 34, 320), x=cw / 2 - 20, z=1910)), *BIRCH)
    up_pane = s3d.material(s3d.at(s3d.box("upper_frosted_pane", cw - 80, 12, 320),
                                   z=1910), *FROST, opacity=0.72)

    # sliding lower frosted sash: z = 1430..1866 above the stool casing
    lw, lh, lz = cw, 436, OZ + CJ
    lo_frame = s3d.material(s3d.join(
        s3d.at(s3d.box("lower_sash_rail", lw, 34, 45), z=lz),
        s3d.at(s3d.box("lower_sash_rail", lw, 34, 45), z=lz + lh - 45),
        s3d.at(s3d.box("lower_sash_stile", 45, 34, lh - 90), x=-(lw / 2 - 22),
               z=lz + 45),
        s3d.at(s3d.box("lower_sash_stile", 45, 34, lh - 90), x=lw / 2 - 22, z=lz + 45),
        s3d.at(s3d.box("sash_pull", 90, 20, 30), y=-27, z=lz + lh - 70)), *BIRCH)
    lo_pane = s3d.material(s3d.at(s3d.box("lower_frosted_pane", lw - 90, 12, lh - 90),
                                   z=lz + 45), *FROST, opacity=0.72)
    bath_sash = s3d.group("bath_sash", lo_frame, lo_pane)
    s3d.joint("bath_sash_slide", bath_sash, on=s3d.bbox(stool, "+Y+Z"),
              kind="prismatic", axis="Z", range=(0, 390))
    return s3d.assembly("c12_win_wall_bathroom_frosted_3x3", *piers, sill_wall,
                        splash, lintel, *jambs, head, stool, up_frame, up_pane,
                        bath_sash)
