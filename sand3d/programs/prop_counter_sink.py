"""prop_counter_sink: 1500 x 650 x 900 kitchen sink unit, 45 kg.

Cabinet 1500 x 650 x 730 (y 0..650) with an interior cavity cut (x -710..710,
y -20..560, z 80..700), one shelf, toe kick; countertop slab 1500 x 650 x 80
(z 730..810); stepped basin cut off-centre left (rim recess 12 deep, bowl 70
deep) with a d50 drain punched into the cavity; matte faucet (base plate,
column to z 900, spout + tip) joined into the body; two overlay cabinet doors
(y 2..22, z 40..728) with recessed panels and finger pulls. Joints
cabinet_door_l / cabinet_door_r: revolute about Z, 0..90 deg, swinging out the
front (-Y). ONE static `body` + two door leaves.
"""
import sand3d as s3d

W, D, H = 1500, 650, 900

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 45.0, "cabinet_door_l": 6.0, "cabinet_door_r": 6.0},
    "root_extras": {
        "propRole": "counter_sink",
        "socketType": "floor",
        "contactDots": [],
    },
}


def build():
    cabinet = s3d.chamfer(s3d.at(s3d.box("body", 1500, 650, 730), y=325, z=0),
                          5, "side")          # y 0..650
    cav = s3d.at(s3d.box("cav_interior", 1420, 580, 620), y=270, z=80)  # y -20..560
    toe = s3d.at(s3d.box("toe_kick", 1340, 30, 40), y=15, z=0)
    body = s3d.cut(cabinet, cav, toe)
    shelf = s3d.at(s3d.box("shelf", 1380, 540, 20), y=290, z=380)
    body = s3d.join(body, shelf)
    top = s3d.chamfer(s3d.at(s3d.box("countertop", 1500, 650, 80), y=325, z=730),
                      6, "top")
    body = s3d.join(body, top)
    basin_rim = s3d.at(s3d.box("basin_rim", 560, 420, 16), x=-200, y=300, z=798)
    basin_bowl = s3d.at(s3d.box("basin_bowl", 500, 380, 74), x=-200, y=300, z=740)
    body = s3d.cut(body, basin_rim, basin_bowl)
    body = s3d.hole(body, 50, on=(-200, 300), depth=45)   # drain into the cavity
    plate = s3d.at(s3d.box("faucet_plate", 130, 60, 12), x=-200, y=590, z=810)
    column = s3d.at(s3d.box("faucet_column", 40, 40, 78), x=-200, y=590, z=822)
    spout = s3d.at(s3d.box("faucet_spout", 40, 170, 40), x=-200, y=535, z=855)
    tip = s3d.at(s3d.box("faucet_tip", 40, 40, 30), x=-200, y=470, z=825)
    body = s3d.join(body, plate, column, spout, tip)
    # two overlay doors, 90 deg, swinging out the front
    door_l = s3d.chamfer(s3d.at(s3d.box("door_l", 744, 20, 688), x=-378, y=12, z=40),
                         2, "side")
    recess = s3d.at(s3d.box("panel_recess_l", 664, 10, 620), x=-378, y=5, z=80)
    door_l = s3d.cut(door_l, recess)
    pull = s3d.at(s3d.box("finger_pull_l", 30, 12, 120), x=-21, y=8, z=600)
    door_l = s3d.cut(door_l, pull)
    door_r = s3d.chamfer(s3d.at(s3d.box("door_r", 744, 20, 688), x=378, y=12, z=40),
                         2, "side")
    recess = s3d.at(s3d.box("panel_recess_r", 664, 10, 620), x=378, y=5, z=80)
    door_r = s3d.cut(door_r, recess)
    pull = s3d.at(s3d.box("finger_pull_r", 30, 12, 120), x=21, y=8, z=600)
    door_r = s3d.cut(door_r, pull)
    s3d.joint("cabinet_door_l", door_l, on=s3d.bbox(body, "-X-Y-Z"),
              axis="-Z", range=(0, 90))
    s3d.joint("cabinet_door_r", door_r, on=s3d.bbox(body, "+X-Y-Z"),
              axis="Z", range=(0, 90))
    return s3d.assembly("prop_counter_sink", body, door_l, door_r)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_counter_sink.glb")
