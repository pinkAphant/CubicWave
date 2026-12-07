"""prop_tool_cupboard: 1000 x 600 x 1800 tall tool cabinet, 50 kg.

Carcass 1000 x 600 x 1800 (y 0..600) with an interior cavity cut (x -460..460,
y -20..520, z 100..1760) and three shelf boards; two overlay doors (z 100..1760,
22 thick, y 2..24) with recessed panels and finger pulls at the inner top
corners. Joints door_l / door_r: revolute about Z, 0..110 deg — door_l pinned
at the left face on axis -Z, door_r at the right face on axis +Z, so both
swing out the front (-Y). ONE static `body` + two door leaves.
"""
import sand3d as s3d

W, D, H = 1000, 600, 1800

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 50.0, "door_l": 11.0, "door_r": 11.0},
    "root_extras": {
        "propRole": "tool_cupboard",
        "socketType": "floor",
        "contactDots": [],
    },
}


def build():
    body = s3d.chamfer(s3d.at(s3d.box("body", 1000, 600, 1800), y=300, z=0),
                       4, ["top", "side"])      # y 0..600
    cav = s3d.at(s3d.box("cav_interior", 920, 540, 1660), y=250, z=100)  # y -20..520
    body = s3d.cut(body, cav)
    for z in (480, 900, 1320):
        shelf = s3d.at(s3d.box(f"shelf_{z}", 900, 520, 20), y=260, z=z)
        body = s3d.join(body, shelf)
    door_l = s3d.chamfer(s3d.at(s3d.box("door_l", 494, 22, 1660),
                                x=-253, y=13, z=100), 2, "side")
    recess = s3d.at(s3d.box("panel_recess_l", 420, 10, 1540), x=-250, y=5, z=160)
    door_l = s3d.cut(door_l, recess)
    pull = s3d.at(s3d.box("finger_pull_l", 30, 12, 140), x=-21, y=8, z=1560)
    door_l = s3d.cut(door_l, pull)
    door_r = s3d.chamfer(s3d.at(s3d.box("door_r", 494, 22, 1660),
                                x=253, y=13, z=100), 2, "side")
    recess = s3d.at(s3d.box("panel_recess_r", 420, 10, 1540), x=250, y=5, z=160)
    door_r = s3d.cut(door_r, recess)
    pull = s3d.at(s3d.box("finger_pull_r", 30, 12, 140), x=21, y=8, z=1560)
    door_r = s3d.cut(door_r, pull)
    s3d.joint("door_l", door_l, on=s3d.bbox(body, "-X-Y-Z"),
              axis="-Z", range=(0, 110))
    s3d.joint("door_r", door_r, on=s3d.bbox(body, "+X-Y-Z"),
              axis="Z", range=(0, 110))
    return s3d.assembly("prop_tool_cupboard", body, door_l, door_r)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_tool_cupboard.glb")
