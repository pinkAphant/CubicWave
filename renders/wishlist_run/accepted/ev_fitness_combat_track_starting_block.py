"""Stylized low-poly track starting block with twin angled foot pedals."""
import sand3d as s3d

ALUMINIUM = ("aluminium", "#C4CCD4")
RUBBER = ("rubber", "#D83228")
STEEL = ("steel", "#2A2E34")

WIDTH = 440
DEPTH = 820
HEIGHT = 220


def build():
    parts = []
    # Slotted aluminium center rail seated at z=0
    rail = s3d.at(
        s3d.material(s3d.box("center_rail", 64, DEPTH, 44), *ALUMINIUM),
        x=0,
        y=0,
        z=0,
    )
    parts.append(rail)

    # Twin angled rubber foot pedals at rear (+Y)
    for side, sx in [("left", -110), ("right", 110)]:
        pedal = s3d.at(
            s3d.material(s3d.box(f"foot_pedal_{side}", 140, 220, 24), *RUBBER),
            x=sx,
            y=240,
            z=120,
            rx=-28,
        )
        strut = s3d.at(
            s3d.material(s3d.box(f"pedal_strut_{side}", 36, 220, 36), *STEEL),
            x=sx,
            y=180,
            z=44,
        )
        parts.extend([pedal, strut])

    # Front angled starting grip bar
    front_bar = s3d.at(
        s3d.material(s3d.box("front_grip_bar", 320, 36, 36), *STEEL),
        x=0,
        y=-320,
        z=44,
    )
    parts.append(front_bar)

    # Rear anchor spikes seated at z=0
    for side, sx in [("left", -160), ("right", 160)]:
        spike = s3d.at(
            s3d.material(s3d.box(f"anchor_spike_{side}", 24, 24, 120), *STEEL),
            x=sx,
            y=360,
            z=0,
        )
        parts.append(spike)

    return s3d.assembly("ev_fitness_combat_track_starting_block", *parts)
