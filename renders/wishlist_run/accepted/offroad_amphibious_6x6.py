"""Six-wheel amphibious skid-steer ATV with boat hull and rollbar."""
import sand3d as s3d

OLIVE = ("plastic", "#4C583E")
DARK = ("plastic", "#24282C")
RUBBER = ("rubber", "#1E2024")
STEEL = ("steel", "#3A4048")
SEAT = ("leather", "#2A2420")

WHEEL_D = 620
WHEEL_W = 220


def build():
    parts = []
    # Sealed boat-tub lower hull seated at z=0
    hull = s3d.at(s3d.material(s3d.box("boat_tub_hull", 1180, 3400, 420), *OLIVE), z=0)
    parts.append(hull)

    # Front and rear boat bow/stern wedges
    bow = s3d.at(s3d.material(s3d.wedge("boat_bow", 1180, 520, 420), *OLIVE), y=-1960, z=0)
    stern = s3d.at(s3d.material(s3d.wedge("boat_stern", 1180, 420, 420), *OLIVE), y=1960, z=0)
    parts.extend([bow, stern])

    # Open cockpit tub, bench seat, and steering column
    cockpit = s3d.at(s3d.material(s3d.box("cockpit_tub", 960, 1100, 260), *DARK), y=120, z=420)
    seat = s3d.at(s3d.material(s3d.box("bench_seat", 880, 420, 120), *SEAT), y=320, z=680)
    seat_back = s3d.at(s3d.material(s3d.box("seat_backrest", 880, 100, 380), *SEAT), y=520, z=680)
    parts.extend([cockpit, seat, seat_back])

    # Rollbar cage (top at z=1780)
    with s3d.facets(8):
        for side, sx in [("left", -460), ("right", 460)]:
            strut = s3d.at(s3d.material(s3d.cylinder(f"rollbar_strut_{side}", 48, 1100), *STEEL), x=sx, y=420, z=680)
            parts.append(strut)
        crossbar = s3d.at(s3d.material(s3d.cylinder("rollbar_crossbar", 48, 968), *STEEL), x=-484, y=420, z=1756, ry=90)
        parts.append(crossbar)

    # Rear outboard motor bracket + engine cowling
    bracket = s3d.at(s3d.material(s3d.box("outboard_bracket", 220, 160, 320), *STEEL), y=2120, z=220)
    engine = s3d.at(s3d.material(s3d.box("outboard_engine", 280, 240, 480), *DARK), y=2180, z=0)
    parts.extend([bracket, engine])

    # Six balloon tires (3 per side, outer width 2180 mm)
    with s3d.facets(14):
        for side, sx in [("left", -1), ("right", 1)]:
            for idx, wy in enumerate([-1280, 0, 1280]):
                tire = s3d.at(
                    s3d.material(s3d.cylinder(f"tire_{side}_{idx}", WHEEL_D, WHEEL_W), *RUBBER),
                    x=sx * 970,
                    y=wy,
                    z=310,
                    ry=90,
                )
                parts.append(tire)

    return s3d.assembly("offroad_amphibious_6x6", *parts)
