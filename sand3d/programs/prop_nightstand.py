"""prop_nightstand: 500 x 450 x 650 nightstand, 14 kg, prismatic drawer.

Carcass: outer box minus a drawer cavity (x -230..230, y 0..430, z 490..610),
an open cubby (same plan, z 40..470) and a toe kick (y 0..30, z 0..40) — real
cut recesses, 20 mm walls, 40 mm top slab. Drawer leaf: front panel + bin
(bottom, sides, back), 15 mm shadow reveal, finger-pull slot cut in the front
top. Joint drawer_slide: prismatic, axis -Y (gl +Z, out the front), 0..300 mm.
ONE static `body` + one moving `drawer` solid.
"""
import sand3d as s3d

W, D, H = 500, 450, 650

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 14.0, "drawer_slide": 6.0},
    "root_extras": {
        "propRole": "nightstand",
        "socketType": "floor",
        "contactDots": [],
    },
}


def build():
    body = s3d.chamfer(s3d.at(s3d.box("body", 500, 450, 650), y=225, z=0),
                       5, ["top", "side"])          # y 0..450
    cav_drawer = s3d.at(s3d.box("cav_drawer", 460, 450, 120), y=205, z=490)  # y -20..430
    cav_cubby = s3d.at(s3d.box("cav_cubby", 460, 450, 430), y=205, z=40)
    toe = s3d.at(s3d.box("toe_kick", 420, 30, 40), y=15, z=0)
    body = s3d.cut(body, cav_drawer, cav_cubby, toe)
    # drawer leaf: front + bin, at rest inside the cavity (15 mm reveal)
    front = s3d.chamfer(s3d.at(s3d.box("drawer_front", 456, 16, 116), y=23, z=492),
                        2, "side")
    drawer = front
    drawer = s3d.join(drawer, s3d.at(s3d.box("bin_bottom", 448, 350, 14), y=206, z=494))
    for sx in (-1, 1):
        drawer = s3d.join(drawer, s3d.at(s3d.box("bin_side", 14, 350, 96),
                                         x=217 * sx, y=206, z=494))
    drawer = s3d.join(drawer, s3d.at(s3d.box("bin_back", 448, 14, 96), y=374, z=494))
    pull = s3d.at(s3d.box("finger_pull", 140, 24, 36), y=20, z=572)
    drawer = s3d.cut(drawer, pull)
    drawer = s3d.chamfer(drawer, 2, "finger_pull")
    s3d.joint("drawer_slide", drawer, on=s3d.bbox(body, "-Y-Z"),
              kind="prismatic", axis="-Y", range=(0, 300))
    return s3d.assembly("prop_nightstand", body, drawer)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_nightstand.glb")
