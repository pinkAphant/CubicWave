"""Riveted silver bullet travel trailer with panoramic front windows and twin axles."""
import sand3d as s3d

ALU = ("aluminium", "#D2D8DE")
DARK = ("painted_metal", "#22262C")
TIRE = ("rubber", "#1B1E22")
GLASS = ("glass", "#D8EEF4")
FABRIC = ("fabric", "#2E5888")
CHROME = ("chrome", "#D8DEE6")

WIDTH = 2380
LENGTH = 6800
HEIGHT = 2680


def build():
    parts = []
    # Twin axle wheels seated at z=0
    with s3d.facets(10):
        for side, wx in [("left", -1080), ("right", 1080)]:
            for axle, wy in [("front", -1200), ("rear", 1200)]:
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"wheel_{side}_{axle}", 520, 180), *TIRE),
                    x=wx,
                    y=wy,
                    z=260,
                    ry=90,
                )
                parts.append(wheel)

    # Undercarriage chassis frame (z=220..340)
    chassis = s3d.at(s3d.material(s3d.box("trailer_chassis", 2120, 6400, 120), *DARK), z=220)
    tongue = s3d.at(s3d.material(s3d.box("tow_tongue", 120, 1100, 80), *DARK), y=-3350, z=240)
    parts.extend([chassis, tongue])

    # Rounded cigar-shaped aluminium hull (z=340..2680)
    hull_raw = s3d.at(
        s3d.material(s3d.extrude("bullet_hull", s3d.rect(2380, 6600, r=420), 2340), *ALU),
        z=340,
    )
    hull_cav = s3d.at(s3d.box("hull_cavity", 2240, 6460, 2200), z=410)
    hull = s3d.cut(hull_raw, hull_cav)
    parts.append(hull)

    # Panoramic front glass window band
    front_glass = s3d.at(s3d.material(s3d.box("front_panoramic_glass", 1680, 30, 680), *GLASS), y=-3290, z=1320)
    parts.append(front_glass)

    # Side panoramic windows
    for side, wx in [("left", -1185), ("right", 1185)]:
        win = s3d.at(s3d.material(s3d.box(f"side_window_{side}", 24, 2400, 620), *GLASS), x=wx, y=-200, z=1360)
        parts.append(win)

    # Roof AC pod (top at z=2680)
    ac_pod = s3d.at(s3d.material(s3d.box("roof_ac_pod", 680, 920, 220), *DARK), y=600, z=2460)
    parts.append(ac_pod)

    # Hinged entry door on right side (+X)
    door_panel = s3d.at(s3d.material(s3d.box("entry_door_panel", 36, 780, 1820), *ALU), x=1175, y=-1600, z=420)
    door_win = s3d.at(s3d.material(s3d.box("entry_door_glass", 20, 480, 520), *GLASS), x=1195, y=-1600, z=1320)
    door_group = s3d.group("entry_door_group", door_panel, door_win)
    parts.append(s3d.joint("entry_door_hinge", door_group, on=s3d.bbox(hull, "+X-Z"), axis="Z", range=(0, 100)))

    # Rolled fabric awning on left side (-X)
    with s3d.facets(8):
        awning = s3d.at(
            s3d.material(s3d.cylinder("rolled_awning", 180, 3200), *FABRIC),
            x=-1160,
            y=-200,
            z=2240,
            rx=90,
        )
        parts.append(awning)

    return s3d.assembly("trailer_airstream_silver", *parts)
