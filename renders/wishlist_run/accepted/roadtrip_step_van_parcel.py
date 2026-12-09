"""Boxy aluminum parcel delivery step-van with sliding cab doors and roll door."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD2")
GLASS = ("glass", "#D8EEF4")
RUBBER = ("rubber", "#1E2024")
STEEL = ("steel", "#2A2E34")
HEADLAMP = ("light", "#F2F6FA")

WHEEL_D = 720
WHEEL_R = WHEEL_D // 2


def _wheel(name, x_pos, y_pos):
    with s3d.facets(14):
        tire = s3d.at(s3d.material(s3d.cylinder(f"{name}_tire", WHEEL_D, 220), *RUBBER),
                      x=x_pos - 110, y=y_pos, z=WHEEL_R, ry=90)
        hub = s3d.at(s3d.material(s3d.cylinder(f"{name}_hub", 380, 240), *STEEL),
                     x=x_pos - 120, y=y_pos, z=WHEEL_R, ry=90)
    return s3d.group(name, tire, hub)


def build():
    parts = []
    # Boxy step-van body (2180 x 5640 x 2580)
    chassis = s3d.at(s3d.material(s3d.box("van_chassis", 2040, 5520, 220), *STEEL), z=220)
    cab_floor = s3d.at(s3d.material(s3d.box("cab_floor", 2120, 1820, 60), *ALU), y=-1820, z=440)
    hood = s3d.at(s3d.material(s3d.box("van_hood", 2120, 1240, 620), *ALU), y=-2160, z=440)
    cab_rear = s3d.at(s3d.material(s3d.box("cab_rear_wall", 2120, 80, 1420), *ALU), y=-920, z=440)
    cab_roof = s3d.at(s3d.material(s3d.box("cab_roof", 2140, 1820, 120), *ALU), y=-1820, z=1860)
    windshield = s3d.at(s3d.material(s3d.box("van_windshield", 1960, 40, 780), *GLASS),
                        y=-2740, z=1080, rx=-12)
    parts.extend([chassis, cab_floor, hood, cab_rear, cab_roof, windshield])

    # Sliding cab doors on left (-X) and right (+X)
    for side, sx in [("left", -1), ("right", 1)]:
        door = s3d.at(s3d.material(s3d.box(f"cab_door_{side}", 40, 860, 1080), *ALU),
                      x=sx * 1060, y=-1820, z=500)
        win = s3d.at(s3d.material(s3d.box(f"cab_door_glass_{side}", 48, 620, 420), *GLASS),
                     x=sx * 1060, y=-1820, z=1120)
        parts.extend([door, win])

    # Rear cargo box (hollowed via cut)
    cargo_outer = s3d.at(s3d.material(s3d.box("cargo_box_outer", 2180, 3640, 2140), *ALU),
                         y=980, z=440)
    cargo_cav = s3d.at(s3d.box("cargo_cavity", 2060, 3520, 2020), y=980, z=500)
    cargo_box = s3d.cut(cargo_outer, cargo_cav)
    parts.append(cargo_box)

    # Rear step bumper
    bumper = s3d.at(s3d.material(s3d.box("rear_step_bumper", 2100, 160, 120), *STEEL),
                    y=2740, z=280)
    parts.append(bumper)

    # Front grille & headlights
    grille = s3d.at(s3d.material(s3d.box("front_grille", 1120, 40, 280), *STEEL),
                    y=-2780, z=620)
    parts.append(grille)
    for side, sx in [("left", -1), ("right", 1)]:
        hl = s3d.at(s3d.material(s3d.box(f"headlamp_{side}", 220, 60, 160), *HEADLAMP),
                    x=sx * 780, y=-2780, z=680)
        parts.append(hl)

    # Sliding rear cargo roll door on -Y face of cargo box
    roll_door = s3d.at(s3d.material(s3d.box("cargo_roll_door", 1920, 40, 1880), *ALU),
                       y=-860, z=520)
    s3d.joint("roll_door_slide", roll_door, on=s3d.bbox(cargo_box, "-Y-Z"),
              kind="prismatic", axis="X", range=(0, 1800))
    parts.append(roll_door)

    # Four wheels (front pair + dual rear pair)
    parts.append(_wheel("wheel_fl", -1010, -1820))
    parts.append(_wheel("wheel_fr", 1010, -1820))
    parts.append(_wheel("wheel_rl", -1010, 1680))
    parts.append(_wheel("wheel_rr", 1010, 1680))

    return s3d.assembly("roadtrip_step_van_parcel", *parts)
