"""1/10 scale off-road RC buggy resting on a maintenance work stand."""
import sand3d as s3d

RED = ("glossy_plastic", "#FF595E")
DARK = ("plastic", "#23262C")
RUBBER = ("rubber", "#1E2024")
BLUE = ("aluminium", "#2A68C8")

WHEEL_D = 96
WHEEL_W = 42


def build():
    parts = []
    # Turntable stand seated at z=0
    with s3d.facets(8):
        stand_base = s3d.at(
            s3d.material(s3d.cylinder("turntable_stand_base", 220, 24), *BLUE),
            x=0,
            y=0,
            z=0,
        )
        stand_post = s3d.at(
            s3d.material(s3d.cylinder("turntable_stand_post", 48, 110), *BLUE),
            x=0,
            y=0,
            z=24,
        )
        stand_top = s3d.at(
            s3d.material(s3d.cylinder("turntable_stand_top", 160, 18), *BLUE),
            x=0,
            y=0,
            z=134,
        )
        parts.extend([stand_base, stand_post, stand_top])

    # RC buggy chassis & body (z=152..240)
    chassis = s3d.at(
        s3d.material(s3d.box("buggy_chassis", 280, 140, 24), *DARK),
        x=0,
        y=0,
        z=152,
    )
    nose = s3d.at(
        s3d.material(s3d.wedge("buggy_wedge_shell", 220, 148, 64, top=48), *RED),
        x=-10,
        y=0,
        z=176,
    )
    cockpit = s3d.at(
        s3d.material(s3d.box("buggy_cockpit_pod", 96, 104, 42), *DARK),
        x=24,
        y=0,
        z=200,
    )
    wing_strut = s3d.at(
        s3d.material(s3d.box("rear_wing_strut", 16, 110, 48), *DARK),
        x=-124,
        y=0,
        z=200,
    )
    rear_wing = s3d.at(
        s3d.material(s3d.box("rear_wing_blade", 44, 164, 14), *DARK),
        x=-124,
        y=0,
        z=248,
    )
    parts.extend([chassis, nose, cockpit, wing_strut, rear_wing])

    # 4 knobby tires
    with s3d.facets(8):
        for i, (wx, wy) in enumerate([
            (-96, -88),
            (-96, 88),
            (96, -88),
            (96, 88),
        ]):
            tire = s3d.at(
                s3d.material(s3d.cylinder(f"knobby_tire_{i}", WHEEL_D, WHEEL_W), *RUBBER),
                x=wx,
                y=wy - WHEEL_W // 2,
                z=48,
                rx=90,
            )
            parts.append(tire)

    return s3d.assembly("hobby_rc_buggy_car_stand", *parts)
