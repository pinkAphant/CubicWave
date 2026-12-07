"""Modular grey office cubicle acoustic partition panel seated at z=0."""
import sand3d as s3d

ALU = ("aluminium", "#8A929A")
RACEWAY = ("painted_metal", "#363B42")
FABRIC = ("fabric", "#8E969E")
OUTLET = ("plastic", "#1E2024")


def build():
    # Vertical connector posts seated on twin low steel stabilizer feet
    post_l = s3d.at(
        s3d.material(s3d.box("connector_post_l", 46, 72, 1498), *ALU),
        x=-725,
        z=22,
    )
    post_r = s3d.at(
        s3d.material(s3d.box("connector_post_r", 46, 72, 1498), *ALU),
        x=725,
        z=22,
    )
    foot_l = s3d.at(
        s3d.material(s3d.box("stabilizer_foot_l", 54, 80, 24), *RACEWAY),
        x=-723,
        z=0,
    )
    foot_r = s3d.at(
        s3d.material(s3d.box("stabilizer_foot_r", 54, 80, 24), *RACEWAY),
        x=723,
        z=0,
    )

    # Top and mid perimeter rails
    top_rail = s3d.at(
        s3d.material(s3d.box("top_perimeter_rail", 1400, 68, 40), *ALU),
        z=1480,
    )
    mid_rail = s3d.at(
        s3d.material(s3d.box("mid_perimeter_rail", 1400, 68, 30), *ALU),
        z=180,
    )

    # Dark lower raceway baseboard with power outlet cutouts
    raceway = s3d.at(
        s3d.material(s3d.box("lower_raceway_baseboard", 1400, 72, 180), *RACEWAY),
        z=0,
    )
    outlets = []
    for ox in (-420, 420):
        outlets.append(
            s3d.at(
                s3d.material(s3d.box(f"power_outlet_{ox}", 56, 78, 36), *OUTLET),
                x=ox,
                z=64,
            )
        )

    # Upholstered cool-grey fabric acoustic tackboard panel
    tackboard = s3d.at(
        s3d.material(s3d.box("acoustic_tackboard", 1400, 60, 1270), *FABRIC),
        z=210,
    )

    return s3d.assembly(
        "office_cubicle_panel_1500",
        post_l,
        post_r,
        foot_l,
        foot_r,
        top_rail,
        mid_rail,
        raceway,
        *outlets,
        tackboard,
    )
