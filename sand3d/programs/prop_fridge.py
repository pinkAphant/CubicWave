"""prop_fridge: 800 x 750 x 1900 fridge-freezer, 75 kg.

Carcass 800 x 750 x 1900 (y 0..750) with an interior cavity cut (x -360..360,
y -20..600, z 90..1830) and two shelf boards; two left-hinged overlay doors
(fridge_door z 40..1140, freezer_door z 1150..1860, 40 thick, y 2..42) with
full-height recessed handle channels at the free (right) edge. Joints
fridge_door / freezer_door: revolute about Z, 0..110 deg, axis -Z so both
swing out the front (-Y). ONE static `body` + two door leaves.
"""
import sand3d as s3d

W, D, H = 800, 750, 1900

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 75.0, "freezer_door": 18.0, "fridge_door": 27.0},
    "root_extras": {
        "propRole": "fridge",
        "socketType": "floor",
        "contactDots": [],
    },
}


def build():
    body = s3d.chamfer(s3d.at(s3d.box("body", 800, 750, 1900), y=375, z=0),
                       4, ["top", "side"])      # y 0..750
    cav = s3d.at(s3d.box("cav_interior", 720, 620, 1740), y=290, z=90)  # y -20..600
    body = s3d.cut(body, cav)
    for z in (600, 1200):
        shelf = s3d.at(s3d.box(f"shelf_{z}", 690, 580, 20), y=310, z=z)
        body = s3d.join(body, shelf)
    # both doors hinge on the left face (x = -400), swing out the front
    fridge_door = s3d.chamfer(s3d.at(s3d.box("fridge_door", 796, 40, 1100),
                                     x=-2, y=22, z=40), 3, "side")
    handle = s3d.at(s3d.box("handle_channel_fridge", 40, 16, 800),
                    x=320, y=8, z=200)
    fridge_door = s3d.cut(fridge_door, handle)
    freezer_door = s3d.chamfer(s3d.at(s3d.box("freezer_door", 796, 40, 710),
                                      x=-2, y=22, z=1150), 3, "side")
    handle = s3d.at(s3d.box("handle_channel_freezer", 40, 16, 530),
                    x=320, y=8, z=1250)
    freezer_door = s3d.cut(freezer_door, handle)
    s3d.joint("fridge_door", fridge_door, on=s3d.bbox(body, "-X-Y-Z"),
              axis="-Z", range=(0, 110))
    s3d.joint("freezer_door", freezer_door, on=s3d.bbox(body, "-X-Y-Z"),
              axis="-Z", range=(0, 110))
    return s3d.assembly("prop_fridge", body, fridge_door, freezer_door)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_fridge.glb")
