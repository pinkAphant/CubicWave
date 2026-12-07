"""Pull-out sleeper sofa seated at z=0 with sliding trundle deck."""
import sand3d as s3d

WALNUT = ("walnut", "#4E3422")
FABRIC = ("fabric", "#6E6A63")
STEEL = ("steel", "#555A60")
FOAM = ("foam", "#DCD8CE")


def build():
    parts = []
    # Short walnut block feet (70 x 70 x 50 at z=0)
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"walnut_foot_{sx}_{sy}", 70, 70, 50), *WALNUT),
                    x=sx * 940,
                    y=sy * 390,
                    z=0,
                )
            )

    # Twin wide arms (170 x 900 x 560 at z=50)
    arm_l = s3d.at(s3d.material(s3d.box("sofa_arm_l", 170, 900, 560), *FABRIC), x=-925, y=10, z=50)
    arm_r = s3d.at(s3d.material(s3d.box("sofa_arm_r", 170, 900, 560), *FABRIC), x=925, y=10, z=50)
    back_frame = s3d.at(s3d.material(s3d.box("back_frame", 1680, 180, 810), *FABRIC), y=370, z=50)
    parts.extend([arm_l, arm_r, back_frame])

    # Lower front carcass cut with cavity (1640 x 720 x 210 at z=60..270)
    base_outer = s3d.at(s3d.material(s3d.box("lower_carcass", 1680, 720, 240), *FABRIC), y=-80, z=50)
    base_cut = s3d.at(s3d.box("trundle_cavity", 1620, 700, 200), y=-100, z=60)
    carcass = s3d.cut(base_outer, base_cut)
    parts.append(carcass)

    # Two seat cushions (z=290..440) and two back cushions (z=440..860)
    for i, cx in enumerate((-420, 420)):
        parts.append(s3d.at(s3d.material(s3d.box(f"seat_cushion_{i}", 830, 660, 150), *FABRIC), x=cx, y=-60, z=290))
        parts.append(s3d.at(s3d.material(s3d.box(f"back_cushion_{i}", 830, 160, 420), *FABRIC), x=cx, y=200, z=440))

    # Sliding trundle sleeper deck on prismatic joint
    t_frame = s3d.at(s3d.material(s3d.box("trundle_steel_frame", 1580, 680, 40), *STEEL), y=-80, z=70)
    t_mattress = s3d.at(s3d.material(s3d.box("trundle_mattress", 1560, 660, 130), *FOAM), y=-80, z=110)
    t_apron = s3d.at(s3d.material(s3d.box("trundle_front_apron", 1600, 24, 190), *FABRIC), y=-432, z=65)
    t_pull_l = s3d.at(s3d.material(s3d.box("trundle_pull_l", 120, 16, 28), *WALNUT), x=-400, y=-452, z=150)
    t_pull_r = s3d.at(s3d.material(s3d.box("trundle_pull_r", 120, 16, 28), *WALNUT), x=400, y=-452, z=150)
    trundle_grp = s3d.group("trundle_group", t_frame, t_mattress, t_apron, t_pull_l, t_pull_r)
    slide = s3d.joint(
        "sleeper_drawer",
        trundle_grp,
        on=s3d.bbox(carcass, "-Y-Z"),
        kind="prismatic",
        axis="-Y",
        range=(0, 680),
    )

    return s3d.assembly("sofa_sleeper_pullout", *parts, slide)
