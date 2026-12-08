"""Compact wasteland mini-bulldozer with crawler tracks and tilting dozer blade."""
import sand3d as s3d

YELLOW = ("painted_metal", "#D8A424")
STEEL = ("steel", "#484E54")
DARK_STEEL = ("steel", "#2E3236")
RUBBER = ("rubber", "#1E2024")
GLASS = ("glass", "#9ED0EC")

WIDTH = 1580
LENGTH = 2680


def build():
    parts = []
    # Twin crawler tracks at z=0 (rx=90 centers Z at track_z)
    track_z = 320
    for side, sx in [("left", -1), ("right", 1)]:
        track = s3d.at(
            s3d.material(s3d.extrude(f"crawler_track_{side}", s3d.ellipse(320, 640), 260), *DARK_STEEL),
            x=sx * 620,
            y=340,
            z=track_z,
            rx=90,
        )
        parts.append(track)

    # Central chassis & engine hood
    chassis = s3d.at(s3d.material(s3d.box("dozer_chassis", 960, 2200, 260), *DARK_STEEL), x=0, y=100, z=260)
    hood = s3d.at(s3d.material(s3d.box("tractor_hood", 680, 1080, 420), *YELLOW), x=0, y=-420, z=520)
    parts.extend([chassis, hood])

    # Open ROPS cage
    cab_floor = s3d.at(s3d.material(s3d.box("operator_deck", 860, 860, 60), *DARK_STEEL), x=0, y=460, z=520)
    parts.append(cab_floor)
    for sx in [-1, 1]:
        for sy in [120, 820]:
            post = s3d.at(
                s3d.material(s3d.box(f"rops_post_{sx}_{sy}", 48, 48, 1100), *YELLOW),
                x=sx * 380,
                y=sy,
                z=580,
            )
            parts.append(post)
    roof = s3d.at(s3d.material(s3d.box("rops_roof", 880, 880, 56), *YELLOW), x=0, y=470, z=1624)
    parts.append(roof)

    # Front curved dozer blade on tilt joint
    blade_main = s3d.at(s3d.material(s3d.box("dozer_blade_main", 1420, 60, 520), *STEEL), x=0, y=-1220, z=40)
    blade_lip = s3d.at(s3d.material(s3d.box("dozer_blade_lip", 1420, 140, 40), *STEEL), x=0, y=-1270, z=20)
    blade_group = s3d.group("dozer_blade_group", blade_main, blade_lip)
    parts.append(s3d.joint("blade_tilt", blade_group, on=s3d.bbox(chassis, "-Y"), kind="revolute", axis="X", range=(-25, 25)))

    # Hydraulic push arms connecting chassis to blade
    for sx in [-1, 1]:
        arm = s3d.at(
            s3d.material(s3d.box(f"hydraulic_arm_{sx}", 64, 560, 64), *DARK_STEEL),
            x=sx * 380,
            y=-920,
            z=420,
        )
        parts.append(arm)

    return s3d.assembly("offroad_crawler_mini_dozer", *parts)
