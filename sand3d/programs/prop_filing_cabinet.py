"""prop_filing_cabinet: 460 x 620 x 1320 vertical file, 28 kg, prismatic top drawer.

Carcass: outer box minus the top drawer cavity (x -210..210, y -20..580,
z 1020..1260), a toe kick (y 0..30, z 0..40), two groove lines dividing the
lower front into three static fronts, and a pull recess per front. The moving
drawer: front panel + bin (bottom, sides, back), 15 mm reveal, finger-pull
slot. Joint drawer_slide: prismatic, axis -Y (gl +Z front), 0..450 mm.
ONE static `body` + one moving drawer solid.
"""
import sand3d as s3d

W, D, H = 460, 620, 1320

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 28.0, "drawer_slide": 7.0},
    "root_extras": {
        "propRole": "filing_cabinet",
        "socketType": "floor",
        "contactDots": [],
    },
}


def build():
    body = s3d.chamfer(s3d.at(s3d.box("body", 460, 620, 1320), y=310, z=0),
                       4, ["top", "side"])          # y 0..620
    cav = s3d.at(s3d.box("cav_drawer", 420, 600, 240), y=280, z=1020)
    toe = s3d.at(s3d.box("toe_kick", 380, 30, 40), y=15, z=0)
    grooves = [s3d.at(s3d.box(f"groove_{z0}", 420, 12, 12), y=6, z=z0)
               for z0 in (350, 682)]
    pulls = [s3d.at(s3d.box(f"front_pull_{z0}", 80, 14, 40), y=7, z=z0)
             for z0 in (305, 637, 977)]
    body = s3d.cut(body, cav, toe, *grooves, *pulls)
    # moving top drawer: front + bin, 15 mm reveal
    front = s3d.chamfer(s3d.at(s3d.box("drawer_front", 416, 16, 236), y=23, z=1022),
                        2, "side")
    drawer = s3d.join(front, s3d.at(s3d.box("bin_bottom", 408, 540, 14),
                                    y=301, z=1024))
    for sx in (-1, 1):
        drawer = s3d.join(drawer, s3d.at(s3d.box("bin_side", 14, 540, 220),
                                         x=201 * sx, y=301, z=1024))
    drawer = s3d.join(drawer, s3d.at(s3d.box("bin_back", 408, 14, 220),
                                     y=564, z=1024))
    pull = s3d.at(s3d.box("finger_pull", 120, 24, 36), y=20, z=1222)
    drawer = s3d.cut(drawer, pull)
    drawer = s3d.chamfer(drawer, 2, "finger_pull")
    s3d.joint("drawer_slide", drawer, on=s3d.bbox(body, "-Y-Z"),
              kind="prismatic", axis="-Y", range=(0, 450))
    return s3d.assembly("prop_filing_cabinet", body, drawer)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_filing_cabinet.glb")
