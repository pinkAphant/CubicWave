"""Retro aluminum teardrop camper trailer with hinged side door and galley hatch."""
import sand3d as s3d

ALU = ("aluminium", "#CFD6DC")
RED = ("painted_metal", "#C83428")
DARK = ("steel", "#2A2E34")
RUBBER = ("rubber", "#1E2024")
GLASS = ("glass", "#7AA8C8")
BRASS = ("brass", "#C99A3B")

WIDTH = 1880
LENGTH = 3960
HEIGHT = 1740


def build():
    parts = []
    # Twin wheels + axle seated at z=0
    with s3d.facets(12):
        for side, wx in [("left", -860), ("right", 860)]:
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"wheel_{side}", 560, 180), *RUBBER),
                x=wx,
                y=-240,
                z=280,
                ry=90,
            )
            hub = s3d.at(
                s3d.material(s3d.cylinder(f"wheel_hub_{side}", 240, 200), *ALU),
                x=wx - 10 if wx < 0 else wx - 190,
                y=-240,
                z=280,
                ry=90,
            )
            parts.extend([wheel, hub])

    axle = s3d.at(s3d.material(s3d.box("trailer_axle", 1720, 80, 80), *DARK), y=-240, z=240)
    chassis = s3d.at(s3d.material(s3d.box("trailer_chassis", 1640, 3400, 120), *DARK), y=0, z=320)
    tongue = s3d.at(s3d.material(s3d.box("a_frame_tongue", 120, 960, 80), *DARK), y=-1980, z=380)
    jack_post = s3d.at(s3d.material(s3d.box("tongue_jack_post", 80, 80, 420), *DARK), y=-2360, z=0)
    jack_foot = s3d.at(s3d.material(s3d.box("tongue_jack_foot", 180, 180, 30), *DARK), y=-2360, z=0)
    parts.extend([axle, chassis, tongue, jack_post, jack_foot])

    # Curved aluminum teardrop shell (1640 x 3400 x 1300 at z=440..1740)
    shell_raw = s3d.at(s3d.material(s3d.box("teardrop_shell", 1640, 3400, 1300), *ALU), y=0, z=440)
    shell_cut = s3d.at(s3d.box("shell_cavity_cut", 1520, 3280, 1180), y=0, z=500)
    shell = s3d.cut(shell_raw, shell_cut)
    parts.append(shell)

    # Red painted_metal fender skirts
    for side, fx in [("left", -840), ("right", 840)]:
        fender = s3d.at(s3d.material(s3d.box(f"fender_skirt_{side}", 100, 960, 360), *RED), x=fx, y=-240, z=320)
        parts.append(fender)

    # Side door on -X (hinged via side_door_hinge)
    door_frame = s3d.at(s3d.material(s3d.box("side_door_panel", 36, 760, 1120), *ALU), x=-826, y=240, z=500)
    door_win = s3d.at(s3d.material(s3d.box("side_door_window", 44, 420, 360), *GLASS), x=-826, y=240, z=1080)
    door_latch = s3d.at(s3d.material(s3d.box("side_door_latch", 48, 40, 120), *BRASS), x=-830, y=540, z=980)
    door_grp = s3d.group("side_door_group", door_frame, door_win, door_latch)
    parts.append(s3d.joint("side_door_hinge", door_grp, on=s3d.bbox(shell, "-X-Y-Z"), axis="Z", range=(0, 105)))

    # Rear lift-up galley hatch on +Y (hinged via galley_hatch_hinge)
    hatch_panel = s3d.at(s3d.material(s3d.box("galley_hatch_panel", 1120, 36, 640), *ALU), y=1706, z=620)
    hatch_trim = s3d.at(s3d.material(s3d.box("galley_hatch_trim", 1160, 44, 40), *RED), y=1706, z=1240)
    hatch_grp = s3d.group("galley_hatch_group", hatch_panel, hatch_trim)
    parts.append(s3d.joint("galley_hatch_hinge", hatch_grp, on=s3d.bbox(shell, "+Y+Z"), axis="X", range=(0, 95)))

    # Front window + roof vent
    front_win = s3d.at(s3d.material(s3d.box("front_window", 680, 44, 420), *GLASS), y=-1706, z=1040)
    roof_vent = s3d.at(s3d.material(s3d.box("roof_vent", 320, 320, 60), *DARK), y=200, z=1740)
    parts.extend([front_win, roof_vent])

    return s3d.assembly("trailer_teardrop_camper", *parts)
