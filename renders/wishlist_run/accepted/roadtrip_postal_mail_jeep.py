"""Boxy right-hand-drive postal delivery truck with rear_hatch_hinge."""
import sand3d as s3d

WHITE = ("painted_metal", "#E4E6E8")
BLUE = ("painted_metal", "#264878")
RUBBER = ("rubber", "#1E2024")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#9ED0EC")
AMBER = ("light", "#FFAA28")

WHEEL_D = 680
WHEEL_R = WHEEL_D // 2
AXLE_Y_FRONT = 1180
AXLE_Y_REAR = -1180
TRACK_X = 740


def _hull():
    body = s3d.material(s3d.box("postal_hull", 1680, 3680, 1220), *WHITE)
    body = s3d.at(body, z=260)
    cab = s3d.material(s3d.box("tall_cab_roof", 1620, 1560, 360), *WHITE)
    cab = s3d.at(cab, y=920, z=1480)
    roof_box = s3d.material(s3d.box("cargo_roof", 1620, 1880, 100), *WHITE)
    roof_box = s3d.at(roof_box, y=-780, z=1480)
    stripe = s3d.material(s3d.box("blue_stripe", 1692, 3692, 220), *BLUE)
    stripe = s3d.at(stripe, z=760)
    return s3d.group("hull_group", body, cab, roof_box, stripe)


def _wheel(name, x, y):
    with s3d.facets(14):
        tire = s3d.material(s3d.cylinder(f"{name}_tire", WHEEL_D, 220), *RUBBER)
        tire = s3d.at(tire, x=x - 110, y=y, z=WHEEL_R, ry=90)
        hub = s3d.material(s3d.cylinder(f"{name}_hub", 340, 240), *STEEL)
        hub = s3d.at(hub, x=x - 120, y=y, z=WHEEL_R, ry=90)
    return s3d.group(name, tire, hub)


def build():
    hull = _hull()
    wheels = [
        _wheel("wheel_fl", TRACK_X, AXLE_Y_FRONT),
        _wheel("wheel_fr", -TRACK_X, AXLE_Y_FRONT),
        _wheel("wheel_rl", TRACK_X, AXLE_Y_REAR),
        _wheel("wheel_rr", -TRACK_X, AXLE_Y_REAR),
    ]

    # Windshield, side glass, grille, bumpers
    ws = s3d.material(s3d.box("windshield", 1420, 30, 520), *GLASS)
    ws = s3d.at(ws, y=1700, z=960)
    grille = s3d.material(s3d.box("grille", 760, 30, 260), *STEEL)
    grille = s3d.at(grille, y=1845, z=560)
    bumper_f = s3d.material(s3d.box("front_bumper", 1680, 120, 160), *STEEL)
    bumper_f = s3d.at(bumper_f, y=1820, z=260)
    bumper_r = s3d.material(s3d.box("rear_bumper", 1680, 120, 160), *STEEL)
    bumper_r = s3d.at(bumper_r, y=-1820, z=260)
    gl = s3d.material(s3d.box("driver_glass", 30, 920, 480), *GLASS)
    gl = s3d.at(gl, x=845, y=920, z=960)
    gr = s3d.material(s3d.box("passenger_glass", 30, 920, 480), *GLASS)
    gr = s3d.at(gr, x=-845, y=920, z=960)

    # Roof strobe
    strobe_base = s3d.material(s3d.box("strobe_base", 220, 140, 40), *STEEL)
    strobe_base = s3d.at(strobe_base, y=920, z=1840)
    strobe = s3d.material(s3d.box("strobe_amber", 180, 110, 120), *AMBER)
    strobe = s3d.at(strobe, y=920, z=1720)

    # Articulated rear hatch
    hatch_panel = s3d.material(s3d.box("rear_hatch_panel", 1480, 40, 1080), *WHITE)
    hatch_panel = s3d.at(hatch_panel, y=-1840, z=320)
    hatch_win = s3d.material(s3d.box("rear_hatch_window", 1100, 50, 420), *GLASS)
    hatch_win = s3d.at(hatch_win, y=-1840, z=860)
    hatch_grp = s3d.group("rear_hatch_group", hatch_panel, hatch_win)
    s3d.joint("rear_hatch_hinge", hatch_grp, on=s3d.bbox(hull, "-Y+Z"), kind="revolute", axis="X", range=(0, 95))

    return s3d.assembly(
        "roadtrip_postal_mail_jeep",
        hull, *wheels, ws, grille, bumper_f, bumper_r, gl, gr, strobe_base, strobe, hatch_grp,
    )
