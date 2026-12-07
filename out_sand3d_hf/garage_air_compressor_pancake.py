"""Portable wheeled twin-tank hot-dog shop air compressor seated at z=0."""
import sand3d as s3d

RED = ("painted_metal", "#C93228")
BLACK = ("painted_metal", "#25282E")
RUBBER = ("rubber", "#22252A")
BRASS = ("brass", "#D8A84E")
ORANGE = ("rubber", "#E86A22")


def build():
    # Dual parallel horizontal red air cylinders (d=170, l=520, facets(12), x=-340..+180)
    with s3d.facets(12):
        tank_l = s3d.at(
            s3d.material(s3d.cylinder("tank_left", 170, 520), *RED),
            x=-340,
            y=-100,
            z=155,
            ry=90,
        )
        tank_r = s3d.at(
            s3d.material(s3d.cylinder("tank_right", 170, 520), *RED),
            x=-340,
            y=100,
            z=155,
            ry=90,
        )

        # Twin rubber wheels at rear (x=210, y=±190, z=85 -> spans y=-210..+210 = 420 mm)
        wheel_l = s3d.at(
            s3d.material(s3d.cylinder("wheel_left", 170, 40), *RUBBER),
            x=210,
            y=-170,
            z=85,
            rx=90,
        )
        wheel_r = s3d.at(
            s3d.material(s3d.cylinder("wheel_right", 170, 40), *RUBBER),
            x=210,
            y=210,
            z=85,
            rx=90,
        )

    axle = s3d.at(
        s3d.material(s3d.box("rear_axle", 40, 370, 28), *BLACK),
        x=210,
        z=71,
    )

    # Front rubber bumper foot at z=0
    front_foot = s3d.at(
        s3d.material(s3d.box("front_bumper_foot", 50, 240, 78), *RUBBER),
        x=-260,
        z=0,
    )

    # Top black motor shroud bridging tanks to rear handle (x=-160..+240)
    shroud = s3d.at(
        s3d.material(s3d.box("motor_shroud", 400, 220, 140), *BLACK),
        x=40,
        z=225,
    )

    # Twin brass pressure dials
    with s3d.facets(8):
        dial_1 = s3d.at(
            s3d.material(s3d.cylinder("pressure_dial_1", 48, 20), *BRASS),
            x=-40,
            y=-45,
            z=365,
        )
        dial_2 = s3d.at(
            s3d.material(s3d.cylinder("pressure_dial_2", 48, 20), *BRASS),
            x=30,
            y=45,
            z=365,
        )

    # Tubular black handle bar rising from rear axle/shroud to z=580 (stops cleanly under grip bar)
    handle_l = s3d.at(
        s3d.material(s3d.box("handle_post_l", 24, 24, 466), *BLACK),
        x=210,
        y=-100,
        z=90,
    )
    handle_r = s3d.at(
        s3d.material(s3d.box("handle_post_r", 24, 24, 466), *BLACK),
        x=210,
        y=100,
        z=90,
    )
    handle_bar = s3d.at(
        s3d.material(s3d.box("handle_grip_bar", 28, 240, 28), *BLACK),
        x=210,
        z=552,
    )

    # Coiled bright-orange rubber air hose looped over handle (reaches x=+340 -> total X = 680 mm)
    with s3d.facets(8):
        hose = s3d.at(
            s3d.material(s3d.torus("coiled_air_hose", 220, 32), *ORANGE),
            x=308,
            z=440,
            ry=90,
        )
        # Connect hose to handle_bar via hose bracket
    hose_bracket = s3d.at(
        s3d.material(s3d.box("hose_bracket", 110, 36, 28), *BLACK),
        x=265,
        z=524,
    )

    return s3d.assembly(
        "garage_air_compressor_pancake",
        tank_l,
        tank_r,
        wheel_l,
        wheel_r,
        axle,
        front_foot,
        shroud,
        dial_1,
        dial_2,
        handle_l,
        handle_r,
        handle_bar,
        hose,
        hose_bracket,
    )
