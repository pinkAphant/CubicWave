"""C12 3000x240x3000 mm mid-century rambler clerestory ribbon-window wall seated at z=0: dark board-and-batten pine lower wall to z=2200, header z=2750..3000, continuous 2400x550 mm ribbon opening with aluminium mullions and a real top-hinged tilting centre transom sash (s3d.joint('clerestory_hinge', transom_sash, kind='revolute', axis='X', range=(-35, 0)))."""
import sand3d as s3d

W, T, H = 3000, 240, 3000
LOW, RIB_H = 2200, 550              # lower wall height, ribbon height
RIB_W = 2400

PINE = ("pine", "#3b4046")
ALU = ("aluminium", "#32373d")
GLASS = ("glass", "#9ed0ec")


def build():
    lower = s3d.material(s3d.box("clerestory_lower_wall", W, T - 24, LOW), *PINE)
    # board-and-batten strips on the exterior face
    battens = [s3d.material(s3d.at(s3d.box("batten", 40, 24, LOW - 16), x=-1400 + i * 400,
                                       y=-T / 2 + 12, z=8), *PINE)
               for i in range(8)]
    header = s3d.material(s3d.at(s3d.box("clerestory_header", W, T, H - LOW - RIB_H),
                                  z=LOW + RIB_H), *PINE)
    pier_w = (W - RIB_W) / 2
    piers = [s3d.material(s3d.at(s3d.box("clerestory_pier", pier_w, T, RIB_H),
                                  x=sx * (W / 2 - pier_w / 2), z=LOW), *PINE)
             for sx in (-1, 1)]

    # aluminium ribbon frame: sill/head tracks plus two mullions splitting three lites
    track = 40
    sill_tr = s3d.material(s3d.at(s3d.box("ribbon_sill_track", RIB_W, T - 40, track),
                                   z=LOW), *ALU)
    head_tr = s3d.material(s3d.at(s3d.box("ribbon_head_track", RIB_W, T - 40, track),
                                   z=LOW + RIB_H - track), *ALU)
    mullions = [s3d.material(s3d.at(s3d.box("ribbon_mullion", track, T - 40,
                                            RIB_H - 2 * track),
                                     x=mx, z=LOW + track), *ALU)
                for mx in (-400, 400)]
    # fixed side lites
    side_panes = [s3d.material(s3d.at(s3d.box("ribbon_fixed_pane", 760, 12,
                                              RIB_H - 2 * track),
                                       x=mx, z=LOW + track), *GLASS, opacity=0.5)
                  for mx in (-800, 800)]

    # top-hinged centre transom sash (760 wide), pivot at its head rail
    sw, sh = 760, RIB_H - 2 * track
    sz = LOW + track
    frame = s3d.material(s3d.join(
        s3d.at(s3d.box("transom_rail", sw, 34, 40), z=sz),
        s3d.at(s3d.box("transom_rail", sw, 34, 40), z=sz + sh - 40),
        s3d.at(s3d.box("transom_stile", 40, 34, sh - 80), x=-(sw / 2 - 20), z=sz + 40),
        s3d.at(s3d.box("transom_stile", 40, 34, sh - 80), x=sw / 2 - 20, z=sz + 40)),
        *ALU)
    pane = s3d.material(s3d.at(s3d.box("transom_pane", sw - 80, 12, sh - 80),
                                 z=sz + 40), *GLASS, opacity=0.5)
    transom_sash = s3d.group("transom_sash", frame, pane)
    s3d.joint("clerestory_hinge", transom_sash, on=s3d.bbox(head_tr, "-Y+Z"),
              kind="revolute", axis="X", range=(-35, 0))
    return s3d.assembly("c12_win_wall_clerestory_3x3", lower, *battens, header,
                        *piers, sill_tr, head_tr, *mullions, *side_panes,
                        transom_sash)
