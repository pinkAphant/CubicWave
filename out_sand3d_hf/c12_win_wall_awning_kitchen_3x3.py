"""C12 3000x240x3000 mm kitchen over-sink exterior window wall seated at z=0: sage pine exterior with tiled ceramic lower backsplash interior, framing a clear 1400x920 mm opening at z=1260..2180, birch casing, and a real top-hinged outward-tilting glazed awning sash (s3d.joint('kitchen_awning_hinge', awning_sash, kind='revolute', axis='X', range=(-45, 0)))."""
import sand3d as s3d

W, T, H = 3000, 240, 3000
OW, OH, OZ = 1400, 920, 1260        # clear opening

PINE = ("pine", "#95a193")
BIRCH = ("birch", "#f4f2ec")
CERAMIC = ("ceramic", "#eceae2")
GLASS = ("glass", "#9ed0ec")


def build():
    pier_w = (W - OW) / 2
    piers = [s3d.material(s3d.at(s3d.box("kitchen_pier", pier_w, T, H),
                                  x=sx * (W / 2 - pier_w / 2), z=0), *PINE)
             for sx in (-1, 1)]
    sill_wall = s3d.material(s3d.at(s3d.box("sink_sill_wall", OW, T - 24, OZ), y=-12,
                                      z=0), *PINE)
    # tiled lower backsplash on the interior face
    splash = s3d.material(s3d.at(s3d.box("backsplash_tile", OW, 24, 1000), y=T / 2 - 12,
                                   z=60), *CERAMIC)
    lintel = s3d.material(s3d.at(s3d.box("kitchen_lintel", OW, T, H - OZ - OH),
                                  z=OZ + OH), *PINE)

    # birch casing lining the opening
    cj = 60
    jambs = [s3d.material(s3d.at(s3d.box("casing_jamb", cj, T, OH),
                                  x=sx * (OW / 2 - cj / 2), z=OZ), *BIRCH)
             for sx in (-1, 1)]
    head = s3d.material(s3d.at(s3d.box("casing_head", OW - 2 * cj, T, cj),
                                z=OZ + OH - cj), *BIRCH)
    stool = s3d.material(s3d.at(s3d.box("casing_stool", OW - 2 * cj, T, cj),
                                 z=OZ), *BIRCH)

    # top-hinged awning sash, pivot at its head rail
    sw, sh = OW - 2 * cj, OH - 2 * cj     # 1280 x 800
    sz = OZ + cj
    rails = [s3d.at(s3d.box("awning_rail", sw, 36, 50), z=sz),
             s3d.at(s3d.box("awning_rail", sw, 36, 50), z=sz + sh - 50)]
    stiles = [s3d.at(s3d.box("awning_stile", 50, 36, sh - 100), x=sx * (sw / 2 - 25),
                      z=sz + 50) for sx in (-1, 1)]
    pane = s3d.material(s3d.at(s3d.box("awning_pane", sw - 100, 12, sh - 100),
                                 z=sz + 50), *GLASS, opacity=0.5)
    sash_frame = s3d.material(s3d.join(rails[0], rails[1], stiles[0], stiles[1]), *BIRCH)
    awning_sash = s3d.group("awning_sash", sash_frame, pane)
    s3d.joint("kitchen_awning_hinge", awning_sash, on=s3d.bbox(head, "-Y+Z"),
              kind="revolute", axis="X", range=(-45, 0))
    return s3d.assembly("c12_win_wall_awning_kitchen_3x3", *piers, sill_wall, splash,
                        lintel, *jambs, head, stool, awning_sash)
