"""Whimsical tropical ultralight paraglider trike pod with teardrop mango fuselage, roll cage, 3-wheel gear, and rear propeller."""
import sand3d as s3d

WHEEL_D = 320
POD_Z = 220

MANGO = ("glossy_plastic", "#F5A623")
CORAL = ("painted_metal", "#E5593F")
CHROME = ("chrome", "#D8DEE4")
RUBBER = ("rubber", "#242629")
DARK = ("leather", "#3A2B22")
ALUM = ("aluminium", "#BFC7CE")
GLASS = ("glass", "#9CD8E8")


def build():
    parts = []
    with s3d.facets(12):
        # Nose wheel + two rear main wheels seated at z = 0
        nose_wheel = s3d.at(
            s3d.material(s3d.cylinder("nose_wheel_tire", WHEEL_D, 90), *RUBBER),
            x=-45, y=-580, z=WHEEL_D // 2, ry=90,
        )
        parts.append(nose_wheel)
        for tag, wx in (("l", -500), ("r", 400)):
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"rear_wheel_{tag}", WHEEL_D + 40, 100), *RUBBER),
                x=wx, y=400, z=(WHEEL_D + 40) // 2, ry=90,
            )
            strut = s3d.at(
                s3d.material(s3d.box(f"landing_strut_{tag}", 44, 50, 440), *CHROME),
                x=-330 if tag == "l" else 330, y=400, z=120, ry=42 if tag == "l" else -42,
            )
            parts.extend([wheel, strut])

        # Rear axle beam connecting both rear wheels and landing struts
        rear_axle = s3d.at(
            s3d.material(s3d.box("rear_axle_beam", 960, 56, 56), *CHROME),
            x=0, y=400, z=152,
        )
        parts.append(rear_axle)

        # Nose strut connecting nose wheel to fuselage
        nose_strut = s3d.at(
            s3d.material(s3d.cylinder("nose_gear_strut", 44, 240), *CHROME),
            y=-580, z=160,
        )
        parts.append(nose_strut)

        # Nose cone overlapping cockpit_fuselage_tub at y = -400
        nose_cone = s3d.at(
            s3d.material(s3d.cone("fuselage_nose_cone", 520, 460, d2=180), *MANGO),
            y=-380, z=POD_Z + 180, rx=90,
        )
        parts.append(nose_cone)

    # Main cockpit tub with carved open seat cavity
    tub = s3d.box("cockpit_fuselage_tub", 560, 880, 380)
    tub_cav = s3d.at(s3d.box("cockpit_seat_cavity", 460, 580, 260), y=-80, z=120)
    tub = s3d.cut(tub, tub_cav)
    s3d.material(tub, *MANGO)
    s3d.at(tub, y=40, z=POD_Z)
    parts.append(tub)

    # Pilot bucket seat & wrap-around windscreen
    seat = s3d.at(
        s3d.material(s3d.box("pilot_bucket_seat", 380, 360, 420), *DARK),
        y=80, z=POD_Z + 120,
    )
    windscreen = s3d.at(
        s3d.material(s3d.box("cockpit_windscreen_pane", 440, 16, 240), *GLASS),
        y=-340, z=POD_Z + 370, rx=28,
    )
    parts.extend([seat, windscreen])

    # Overhead tubular roll cage mast
    for tag, rx in (("l", -240), ("r", 240)):
        hoop_leg = s3d.at(
            s3d.material(s3d.box(f"roll_cage_upright_{tag}", 36, 40, 680), *CORAL),
            x=rx, y=280, z=POD_Z + 380,
        )
        parts.append(hoop_leg)
    top_bar = s3d.at(
        s3d.material(s3d.box("roll_cage_top_bar", 520, 44, 40), *CORAL),
        y=280, z=POD_Z + 1060,
    )
    parts.append(top_bar)

    # Rear engine block + 3-blade pusher propeller (offset blades 6mm in Y to avoid coplanar overlap)
    engine = s3d.at(
        s3d.material(s3d.box("rear_engine_block", 260, 240, 240), *ALUM),
        y=560, z=POD_Z + 180,
    )
    parts.append(engine)
    with s3d.facets(10):
        spinner = s3d.at(
            s3d.material(s3d.cone("prop_spinner_cone", 110, 120), *CORAL),
            y=660, z=POD_Z + 250, rx=-90,
        )
        parts.append(spinner)
    for i in range(3):
        ang = i * 120
        blade = s3d.at(
            s3d.material(s3d.box(f"propeller_blade_{i}", 54, 16, 420), *MANGO),
            y=684 + i * 6, z=POD_Z + 40, ry=ang,
        )
        parts.append(blade)

    return s3d.assembly("mng_paraglider_trike_pod", *parts)
