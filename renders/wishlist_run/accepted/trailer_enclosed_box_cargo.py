"""V-nose enclosed cargo trailer with twin axles and rear ramp door."""
import sand3d as s3d

CREAM = ("painted_metal", "#EAE8E0")
STEEL = ("steel", "#363B42")
DIAMOND = ("brushed_steel", "#7A828A")
RUBBER = ("rubber", "#1E2024")
ALU = ("aluminium", "#C4CCD2")
RED = ("light", "#C82824")

WHEEL_D = 620
AXLE_Z = WHEEL_D // 2


def build():
    parts = []
    # Twin-axle undercarriage frame seated at z=0
    for side, sx in [("left", -1), ("right", 1)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_rail_{side}", 90, 5040, 110), *STEEL), x=sx * 960, z=AXLE_Z))
    for i, ay in enumerate([-1240, -520, 1240, 1940]):
        parts.append(s3d.at(s3d.material(s3d.box(f"cross_member_{i}", 1920, 90, 80), *STEEL), y=ay, z=AXLE_Z + 10))

    with s3d.facets(10):
        for i, (wx, wy) in enumerate([(-1080, -1240), (1080, -1240), (-1080, -520), (1080, -520)]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tire_{i}", WHEEL_D, 220), *RUBBER), x=wx - 110, y=wy, z=AXLE_Z, ry=90))
            hx = wx - 124 if wx < 0 else wx + 104
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rim_{i}", 340, 20), *ALU), x=hx, y=wy, z=AXLE_Z, ry=90))

    # V-nose front cone + main cargo box (2240 x 4940 x 2120)
    box_z = 420
    box_h = 2060
    parts.append(s3d.at(s3d.material(s3d.box("cargo_floor", 2240, 4940, 60), *CREAM), z=box_z))
    parts.append(s3d.at(s3d.material(s3d.box("cargo_roof", 2240, 4940, 60), *CREAM), z=box_z + box_h - 60))
    parts.append(s3d.at(s3d.material(s3d.box("cargo_wall_left", 50, 4940, box_h - 120), *CREAM), x=-1095, z=box_z + 60))
    parts.append(s3d.at(s3d.material(s3d.box("cargo_wall_right", 50, 4940, box_h - 120), *CREAM), x=1095, z=box_z + 60))
    parts.append(s3d.at(s3d.material(s3d.box("cargo_wall_front", 2140, 50, box_h - 120), *CREAM), y=-2445, z=box_z + 60))

    # V-nose front wedge cone
    nose_pts = [(-1095, -2470), (0, -2920), (1095, -2470)]
    nose = s3d.extrude("v_nose_cone", s3d.poly(nose_pts), box_h)
    parts.append(s3d.at(s3d.material(nose, *CREAM), z=box_z))

    # Diamond-plate rock guard on nose tip
    parts.append(s3d.at(s3d.material(s3d.box("rock_guard", 420, 30, 680), *DIAMOND), y=-2905, z=box_z + 120))

    # Rear ramp door on hinge
    ramp_door = s3d.at(s3d.material(s3d.box("rear_ramp_door", 2140, 50, box_h - 120), *CREAM), y=2445, z=box_z + 60)
    ramp_handle = s3d.at(s3d.material(s3d.box("ramp_latch", 160, 30, 60), *STEEL), y=2485, z=box_z + 980)
    door_grp = s3d.group("rear_door_group", ramp_door, ramp_handle)
    parts.append(s3d.joint("rear_door_hinge", door_grp, on=s3d.bbox(parts[6], "+Y+Z"), kind="revolute", axis="Z", range=(0, 110)))

    # Side rub rails & rear tail lights
    for side, sx in [("left", -1), ("right", 1)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"rub_rail_{side}", 24, 4200, 60), *ALU), x=sx * 1126, y=100, z=box_z + 640))
        parts.append(s3d.at(s3d.material(s3d.box(f"taillight_{side}", 120, 40, 180), *RED), x=sx * 980, y=2490, z=box_z + 320))

    return s3d.assembly("trailer_enclosed_box_cargo", *parts)
