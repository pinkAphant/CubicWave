"""Rusted 40ft double-end pass-through tunnel shipping container at z=0 (12192x2438x2591mm)."""
import sand3d as s3d

RUST = ("painted_metal", "#A65A32")
BRUSHED = ("brushed_steel", "#BCC4CC")
OAK = ("oak", "#A47647")


def build():
    outer = s3d.box("tunnel_outer", 12192, 2438, 2591)
    inner_cut = s3d.at(s3d.box("tunnel_bore_cut", 12260, 2260, 2380), x=0, y=0, z=105)
    shell = s3d.at(s3d.material(s3d.cut(outer, inner_cut), *RUST), x=0, y=0, z=0)
    deck = s3d.at(s3d.material(s3d.box("oak_tunnel_deck", 12100, 2250, 36), *OAK), x=0, y=0, z=90)

    # Front (-X) and Rear (+X) twin hinged cargo doors
    fl = s3d.at(s3d.material(s3d.box("front_door_left", 40, 1120, 2360), *RUST), x=-6070, y=565, z=110)
    s3d.joint("front_door_left_hinge", fl, on=s3d.bbox(shell, "-X+Y-Z"), kind="revolute", axis="Z", range=(0, 250))
    fr = s3d.at(s3d.material(s3d.box("front_door_right", 40, 1120, 2360), *RUST), x=-6070, y=-565, z=110)
    s3d.joint("front_door_right_hinge", fr, on=s3d.bbox(shell, "-X-Y-Z"), kind="revolute", axis="Z", range=(-250, 0))

    rl = s3d.at(s3d.material(s3d.box("rear_door_left", 40, 1120, 2360), *RUST), x=6070, y=565, z=110)
    s3d.joint("rear_door_left_hinge", rl, on=s3d.bbox(shell, "+X+Y-Z"), kind="revolute", axis="Z", range=(0, 250))
    rr = s3d.at(s3d.material(s3d.box("rear_door_right", 40, 1120, 2360), *RUST), x=6070, y=-565, z=110)
    s3d.joint("rear_door_right_hinge", rr, on=s3d.bbox(shell, "+X-Y-Z"), kind="revolute", axis="Z", range=(-250, 0))

    return s3d.assembly("container_40ft_rusted_tunnel", shell, deck, fl, fr, rl, rr)
