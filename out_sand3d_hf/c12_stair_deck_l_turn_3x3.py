"""c12_stair_deck_l_turn_3x3: exterior L-turn raised deck staircase with timber guardrails."""
import sand3d as s3d

PINE = ("pine", "#aa8152")
CONCRETE = ("concrete", "#b9b5aa")


def build():
    parts = []

    # flight 1: 5 steps climbing +X at y=-900
    for k in range(5):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"step1_{k}", 240, 1200 - 8 * k, 150 * (k + 1)),
                   x=-1380 + 240 * k, y=-900, z=0),
            *PINE))

    # landing platform on four posts + concrete piers
    parts.append(s3d.material(
        s3d.at(s3d.box("landing_deck", 1200, 1200, 60), x=300, y=-900, z=686), *PINE))
    for i, (px, py) in enumerate([(-230, -1420), (830, -1420), (-230, -370), (830, -370)]):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"landing_post_{i}", 120, 120, 650), x=px, y=py, z=50), *PINE))
    for i, (px, py) in enumerate([(-180, -1370), (830, -1370), (-180, -360), (830, -360)]):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"landing_pier_{i}", 240, 240, 60), x=px, y=py, z=0), *CONCRETE))

    # flight 2: 5 steps climbing +Y at x=310
    for j in range(5):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"step2_{j}", 1200 - 8 * j, 300, 160 + 150 * j - 2 * j),
                   x=310, y=-160 + 280 * j, z=740 + 2 * j),
            *PINE))

    # upper deck apron at +Y
    parts.append(s3d.material(
        s3d.at(s3d.box("upper_apron", 1800, 400, 1496), x=600, y=1300, z=0), *PINE))

    # landing guardrails
    for i, (px, py) in enumerate([(-230, -1420), (830, -1420), (830, -370)]):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"landing_guard_post_{i}", 90, 90, 690), x=px, y=py, z=740), *PINE))
    parts.append(s3d.material(
        s3d.at(s3d.box("landing_rail_front", 1170, 90, 90), x=320, y=-1455, z=1360), *PINE))
    parts.append(s3d.material(
        s3d.at(s3d.box("landing_rail_side", 90, 1170, 90), x=855, y=-890, z=1356), *PINE))

    # flight 2 side guardrails
    for i, gx in enumerate((-245, 845)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"flight2_rail_{i}", 90, 1100, 90), x=gx, y=250, z=1360), *PINE))
        for j, (py, pz, ph) in enumerate([(0, 1040, 390), (400, 1190, 240), (700, 1340, 90)]):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"flight2_post_{i}_{j}", 70, 70, ph), x=gx, y=py, z=pz), *PINE))

    return s3d.assembly("c12_stair_deck_l_turn_3x3", *parts)
