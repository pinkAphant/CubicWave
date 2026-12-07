"""Industrial stacked-container compound outpost at z=0 (7200x3600x5220 mm)."""
import sand3d as s3d

ORANGE = ("painted_metal", "#B84A27")
BLUE = ("painted_metal", "#235A96")
STEEL = ("steel", "#343A42")
OAK = ("oak", "#B88A54")


def build():
    parts = []
    # Lower rust-orange 20ft container (6058 x 2438 x 2591 at z=0..2591) hollowed from -X
    low_outer = s3d.at(s3d.material(s3d.box("lower_container", 6058, 2438, 2591), *ORANGE), x=-571, z=0)
    low_cav = s3d.at(s3d.box("lower_cavity", 5858, 2238, 2391), x=-691, z=100)
    lower_cont = s3d.cut(low_outer, low_cav)
    parts.append(lower_cont)

    # Real hinged double rear cargo doors on -X end
    door_l = s3d.at(s3d.material(s3d.box("lower_door_left", 40, 1110, 2380), *ORANGE), x=-3600, y=-560, z=105)
    hinge_l = s3d.joint(
        "lower_door_left_hinge",
        door_l,
        on=s3d.bbox(lower_cont, "-X-Y-Z"),
        kind="revolute",
        axis="Z",
        range=(0, 250),
    )
    door_r = s3d.at(s3d.material(s3d.box("lower_door_right", 40, 1110, 2380), *ORANGE), x=-3600, y=560, z=105)
    hinge_r = s3d.joint(
        "lower_door_right_hinge",
        door_r,
        on=s3d.bbox(lower_cont, "-X+Y-Z"),
        kind="revolute",
        axis="Z",
        range=(-250, 0),
    )

    # Second offset blue container rotated 15 deg across roof (z=2591..5220, fits within 7200 x 3600)
    up_outer = s3d.at(s3d.material(s3d.box("upper_container", 5500, 2200, 2629), *BLUE), x=640, y=0, z=2591, rz=15)
    up_cav = s3d.at(s3d.box("upper_cavity", 5250, 1960, 2400), x=640, y=100, z=2691, rz=15)
    upper_cont = s3d.cut(up_outer, up_cav)
    parts.append(upper_cont)

    # Exterior bolted steel safety railings on lower roof deck (stepped in Z to avoid coplanar z=2591)
    parts.append(s3d.at(s3d.material(s3d.box("roof_rail_f", 2400, 40, 1000), *STEEL), x=-2360, y=-1160, z=2586))
    parts.append(s3d.at(s3d.material(s3d.box("roof_rail_b", 2400, 40, 1000), *STEEL), x=-2360, y=1160, z=2586))

    # Straight steel caged access ladder climbing side from z=0 to upper deck (reaches y=-1800)
    parts.append(s3d.at(s3d.material(s3d.box("ladder_rail_l", 40, 40, 2650), *STEEL), x=-2400, y=-1500, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ladder_rail_r", 40, 40, 2650), *STEEL), x=-1960, y=-1500, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ladder_bridge", 480, 320, 40), *OAK), x=-2180, y=-1320, z=2595))
    for ir in range(8):
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"ladder_rung_{ir}", 400, 24, 24), *STEEL),
                x=-2180,
                y=-1500,
                z=240 + ir * 320,
            )
        )
    parts.append(s3d.at(s3d.material(s3d.box("ladder_cage_back", 480, 40, 1400), *STEEL), x=-2180, y=-1806, z=1200))
    parts.append(s3d.at(s3d.material(s3d.box("ladder_cage_arm_l", 32, 300, 40), *STEEL), x=-2400, y=-1650, z=1200))
    parts.append(s3d.at(s3d.material(s3d.box("ladder_cage_arm_r", 32, 300, 40), *STEEL), x=-1960, y=-1650, z=1200))

    return s3d.assembly("container_20ft_stacked_pair_bridge", *parts, hinge_l, hinge_r)
