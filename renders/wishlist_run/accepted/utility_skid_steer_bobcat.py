"""Compact skid-steer loader with lift arms, bucket, and four tires."""
import sand3d as s3d

ORANGE = ("painted_metal", "#E49A24")
STEEL = ("steel", "#2C3034")
BUCKET = ("steel", "#464A50")
RUBBER = ("rubber", "#1E2024")
GLASS = ("glass", "#9ED0EC")

WHEEL_D = 620
WHEEL_W = 220


def build():
    parts = []
    # Four chunky low-poly tires seated at z=0
    with s3d.facets(12):
        for side, wx in [("left", -620), ("right", 620)]:
            for axle, wy in [("front", 920), ("rear", -920)]:
                tire = s3d.at(
                    s3d.material(s3d.cylinder(f"tire_{side}_{axle}", WHEEL_D, WHEEL_W), *RUBBER),
                    x=wx - WHEEL_W // 2,
                    y=wy,
                    z=WHEEL_D // 2,
                    ry=90,
                )
                parts.append(tire)

    # Central chassis deck
    chassis = s3d.at(s3d.material(s3d.box("chassis_deck", 1020, 2200, 260), *STEEL), z=320)
    parts.append(chassis)

    # Rear counterweight engine cowling
    engine = s3d.at(s3d.material(s3d.box("engine_cowling", 960, 780, 560), *ORANGE), y=-720, z=580)
    parts.append(engine)

    # Front operator cab floor + rear seat + overhead mesh safety cage
    cab_floor = s3d.at(s3d.material(s3d.box("cab_floor", 920, 960, 80), *STEEL), y=180, z=580)
    seat = s3d.at(s3d.material(s3d.box("operator_seat", 480, 460, 480), *RUBBER), y=-120, z=660)
    parts.extend([cab_floor, seat])

    for side, cx in [("left", -440), ("right", 440)]:
        for pos, cy in [("front", 620), ("rear", -260)]:
            post = s3d.at(
                s3d.material(s3d.box(f"cage_post_{side}_{pos}", 56, 56, 1320), *STEEL),
                x=cx,
                y=cy,
                z=660,
            )
            parts.append(post)

    roof = s3d.at(s3d.material(s3d.box("safety_cage_roof", 960, 980, 60), *STEEL), y=180, z=1920)
    parts.append(roof)

    # Front lift arms + tilting bucket
    for side, ax in [("left", -480), ("right", 480)]:
        arm = s3d.at(s3d.material(s3d.box(f"lift_arm_{side}", 70, 1180, 90), *ORANGE), x=ax, y=1080, z=480)
        parts.append(arm)

    bucket_floor = s3d.at(s3d.material(s3d.box("bucket_floor", 1120, 560, 40), *BUCKET), y=1920, z=120)
    bucket_back = s3d.at(s3d.material(s3d.box("bucket_back", 1120, 40, 480), *BUCKET), y=1660, z=120)
    bucket_side_l = s3d.at(s3d.material(s3d.box("bucket_side_l", 40, 560, 420), *BUCKET), x=-540, y=1920, z=120)
    bucket_side_r = s3d.at(s3d.material(s3d.box("bucket_side_r", 40, 560, 420), *BUCKET), x=540, y=1920, z=120)
    bucket_group = s3d.group("bucket_tilt_group", bucket_floor, bucket_back, bucket_side_l, bucket_side_r)
    parts.append(s3d.joint("bucket_tilt", bucket_group, on=s3d.bbox(chassis, "+Y+Z"), kind="revolute", axis="X", range=(-35, 45)))

    return s3d.assembly("utility_skid_steer_bobcat", *parts)
