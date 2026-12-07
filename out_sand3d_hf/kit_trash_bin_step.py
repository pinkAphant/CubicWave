"""kit_trash_bin_step — 16-gon brushed-steel cylindrical step bin with domed lid."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4C9CF")
BLACK = ("glossy_plastic", "#24272B")


def build():
    parts = []
    with s3d.facets(12):
        ring = s3d.at(s3d.material(s3d.cylinder("base_ring", 320, 20), *BLACK), z=0)
        wall = s3d.at(s3d.material(s3d.tube("bin_wall", 320, 296, 580), *STEEL), z=20)
        rim = s3d.at(s3d.material(s3d.tube("bin_rim", 312, 292, 10), *STEEL), z=595)
        parts += [ring, wall, rim]
        pedal = s3d.box("foot_pedal", 150, 36, 28)
        pedal = s3d.chamfer(pedal, 8, edges="all")
        pedal = s3d.at(s3d.material(pedal, *BLACK), y=-173, z=12)
        parts.append(pedal)
        s3d.joint("step_pedal_hinge", pedal, on=s3d.bbox(wall, "-Y-Z"),
                  kind="revolute", axis="X", range=(-18, 0))
        lid = s3d.at(s3d.material(s3d.dome("domed_lid", 316, 40), *STEEL), z=600)
        parts.append(lid)
        s3d.joint("lid_hinge", lid, on=s3d.bbox(wall, "+Y+Z"),
                  kind="revolute", axis="X", range=(0, 88))
        knuckle = s3d.at(s3d.material(s3d.cylinder("rear_knuckle", 30, 16), *BLACK),
                         x=-8, y=150, z=598, ry=90)
        parts.append(knuckle)
    return s3d.assembly("kit_trash_bin_step", *parts)
