"""Heavy-duty 6-outlet surge-protector power strip lying flat at z=0."""
import sand3d as s3d

BEIGE = ("plastic", "#DCD6C6")
SWITCH_RED = ("light", "#FF3B30")
SOCKET = ("plastic", "#B8B2A2")
RUBBER = ("rubber", "#23262A")


def build():
    # Main housing (286 x 68 x 28) shifted -12 mm in X so cord collar reaches +155
    housing = s3d.at(
        s3d.material(s3d.box("strip_housing", 286, 68, 28), *BEIGE),
        x=-12,
        z=0,
    )

    # Glowing red rocker power switch at -X end (top at z=36)
    switch = s3d.at(
        s3d.material(s3d.box("power_switch", 24, 28, 12), *SWITCH_RED),
        x=-124,
        z=24,
    )

    # 6 distinct recessed socket blocks along top face
    sockets = []
    for i in range(6):
        sx = -82 + i * 36
        sock = s3d.at(
            s3d.material(s3d.box(f"outlet_socket_{i}", 26, 44, 10), *SOCKET),
            x=sx,
            z=22,
        )
        sockets.append(sock)

    # Stubby black rubber strain-relief cord collar at +X end (reaches x=+155 -> 310 mm total)
    with s3d.facets(10):
        collar = s3d.at(
            s3d.material(s3d.cylinder("cord_collar", 26, 24), *RUBBER),
            x=131,
            z=14,
            ry=90,
        )

    return s3d.assembly(
        "tech_power_strip_6outlet",
        housing,
        switch,
        *sockets,
        collar,
    )
