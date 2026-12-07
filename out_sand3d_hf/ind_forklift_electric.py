"""Compact yellow counterbalance electric warehouse forklift (1160x2480x2160 mm).

Counterweight body on 4 rubber wheels, open operator compartment, 4-post ROPS cage
with amber beacon, twin mast rails with sliding carriage and pallet forks.
"""
import sand3d as s3d

YELLOW = ("painted_metal", "#E4AE1E")
DARK = ("painted_metal", "#2A2E33")
RUBBER = ("rubber", "#1D1F22")
LEATHER = ("leather", "#2E2A26")
AMBER = ("light", "#FFAE22")
STEEL = ("brushed_steel", "#7A828A")


def build():
    parts = []
    with s3d.facets(14):
        for tag, x, y, d in (("fl", 320, -800, 500), ("fr", -580, -800, 500),
                             ("rl", 320, 800, 460), ("rr", -580, 800, 460)):
            parts.append(s3d.at(s3d.material(s3d.cylinder("tire_" + tag, d, 260), *RUBBER), ry=90, x=x, y=y, z=d / 2))

    body = s3d.chamfer(s3d.at(s3d.material(s3d.box("counterweight_body", 1000, 1100, 900), *YELLOW), y=690, z=280), 40)
    parts.append(body)
    parts.append(s3d.at(s3d.material(s3d.box("chassis_deck", 900, 1600, 220), *YELLOW), z=270))
    parts.append(s3d.at(s3d.material(s3d.box("operator_seat", 480, 420, 130), *LEATHER), y=550, z=1170))
    parts.append(s3d.at(s3d.material(s3d.box("seat_back", 480, 130, 520), *LEATHER), y=720, z=1230))
    parts.append(s3d.at(s3d.material(s3d.cylinder("steering_column", 70, 430), *DARK), y=-300, z=480))
    parts.append(s3d.at(s3d.material(s3d.cylinder("steering_wheel", 300, 40), *DARK), y=-300, z=890))
    parts.append(s3d.at(s3d.material(s3d.box("hydraulic_levers", 260, 140, 130), *DARK), x=200, y=500, z=1230))

    for tag, x, y in (("fl", -420, -150), ("fr", 420, -150), ("rl", -420, 650), ("rr", 420, 650)):
        parts.append(s3d.at(s3d.material(s3d.box("rops_post_" + tag, 80, 80, 1000), *DARK), x=x, y=y, z=1130))
    parts.append(s3d.at(s3d.material(s3d.box("rops_roof", 960, 960, 70), *DARK), y=250, z=2086))
    parts.append(s3d.at(s3d.material(s3d.cylinder("amber_beacon", 120, 134), *AMBER), y=-100, z=2026))

    parts.append(s3d.at(s3d.material(s3d.box("mast_rail_l", 120, 160, 2000), *DARK), x=380, y=-1120, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("mast_rail_r", 120, 160, 2000), *DARK), x=-380, y=-1120, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("mast_top_beam", 660, 240, 120), *DARK), y=-1120, z=1960))
    parts.append(s3d.at(s3d.material(s3d.box("mast_base_plate", 800, 460, 60), *DARK), y=-1010, z=4))

    carriage = s3d.at(s3d.material(s3d.box("fork_carriage", 800, 90, 560), *STEEL), y=-1030, z=400)
    fork_l = s3d.at(s3d.material(s3d.box("fork_tine_l", 130, 1150, 80), *STEEL), x=280, y=-575, z=340)
    fork_r = s3d.at(s3d.material(s3d.box("fork_tine_r", 130, 1150, 80), *STEEL), x=-280, y=-575, z=340)
    lift = s3d.group("fork_lift_group", carriage, fork_l, fork_r)
    s3d.joint("mast_fork_lift", lift, on=s3d.bbox(parts[17], "-Y-Z"), kind="prismatic", axis="Z", range=(0, 1650))
    parts.append(lift)

    return s3d.assembly("ind_forklift_electric", *parts)
