"""C12 3 m heavy bank vault blast-door wall module with locking bolts and capstan."""
import math
import sand3d as s3d

CONCRETE = ("concrete", "#8C9094")
STEEL = ("brushed_steel", "#AEB6BE")
DOOR_STEEL = ("brushed_steel", "#C4CCD4")
CHROME = ("chrome", "#E0E6EC")
BRASS = ("brass", "#D4A446")

WIDTH = 3000
DEPTH = 560
HEIGHT = 3000


def build():
    parts = []
    # Reinforced concrete surround wall (3000 x 560 x 3000) with deeply cut walk-through doorway (1160x560x2120)
    wall_outer = s3d.at(s3d.material(s3d.box("vault_surround_wall", WIDTH, DEPTH, HEIGHT), *CONCRETE), z=0)
    door_cut = s3d.at(s3d.box("vault_doorway_cut", 1160, DEPTH + 20, 2120), z=0)
    wall = s3d.cut(wall_outer, door_cut)
    parts.append(wall)

    # Brushed-steel doorway frame surround (inset from wall z=0, y=+-280, and door_cut x=+-580)
    frame_l = s3d.at(s3d.material(s3d.box("vault_frame_left", 140, DEPTH - 40, 2120), *STEEL), x=-654, z=10)
    frame_r = s3d.at(s3d.material(s3d.box("vault_frame_right", 140, DEPTH - 40, 2120), *STEEL), x=654, z=10)
    frame_t = s3d.at(s3d.material(s3d.box("vault_frame_top", 1448, DEPTH - 40, 140), *STEEL), z=2130)
    parts.extend([frame_l, frame_r, frame_t])

    # Oversized twin-knuckle steel crane hinge assembly on -X (stepped 4 mm forward from frame)
    crane_hinge = s3d.at(s3d.material(s3d.box("vault_crane_hinge", 140, 120, 1800), *STEEL), x=-640, y=-204, z=160)
    parts.append(crane_hinge)

    # Massive 240 mm-thick brushed-steel armored vault door slab hinged via vault_door_hinge
    door_slab = s3d.at(s3d.material(s3d.box("vault_door_slab", 1140, 240, 2100), *DOOR_STEEL), y=-100, z=10)
    door_parts = [door_slab]

    # 10 protruding chrome cylindrical locking bolts (d=56, facets(8))
    with s3d.facets(8):
        for bz in (240, 620, 1000, 1380, 1760):
            for bx in (-590, 560):
                bolt = s3d.at(
                    s3d.material(s3d.cylinder(f"vault_bolt_{bx}_{bz}", 56, 60), *CHROME),
                    x=bx,
                    y=-100,
                    z=bz,
                    ry=90,
                )
                door_parts.append(bolt)

        # Twin combination dial bezels (seated flush on door front y=-220)
        for dx in (-220, 220):
            dial = s3d.at(
                s3d.material(s3d.cylinder(f"vault_combo_dial_{dx}", 120, 36), *BRASS),
                x=dx,
                y=-218,
                z=1320,
                rx=90,
            )
            door_parts.append(dial)

    door_grp = s3d.group("vault_door_group", *door_parts)
    door_joint = s3d.joint(
        "vault_door_hinge",
        door_grp,
        on=s3d.bbox(wall, "-X-Y"),
        kind="revolute",
        axis="-Z",
        range=(0, 115),
    )
    parts.append(door_joint)

    # Central 3-spoke brass-and-chrome locking capstan wheel rotating via vault_wheel_spin
    with s3d.facets(10):
        wheel_rim = s3d.at(s3d.material(s3d.torus("vault_capstan_rim", 360, 36), *CHROME), y=-246, z=1060, rx=90)
        wheel_hub = s3d.at(s3d.material(s3d.cylinder("vault_capstan_hub", 110, 60), *BRASS), y=-216, z=1060, rx=90)
    wheel_spokes = []
    for i in range(3):
        ang = math.radians(i * 120)
        sx = int(round(115 * math.sin(ang)))
        sz = 1060 + int(round(115 * math.cos(ang)))
        spoke = s3d.at(
            s3d.material(s3d.box(f"vault_capstan_spoke_{i + 1}", 32, 32, 140), *BRASS),
            x=sx,
            y=-246,
            z=sz,
            ry=i * 120,
        )
        wheel_spokes.append(spoke)
    wheel_grp = s3d.group("vault_wheel_group", wheel_rim, wheel_hub, *wheel_spokes)
    wheel_joint = s3d.joint(
        "vault_wheel_spin",
        wheel_grp,
        on=s3d.bbox(wall, "-Y"),
        kind="revolute",
        axis="Y",
        range=(-360, 360),
    )
    parts.append(wheel_joint)

    return s3d.assembly("bank_vault_door_3m", *parts)
