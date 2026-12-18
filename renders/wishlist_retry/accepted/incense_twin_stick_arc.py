"""Minimalist arched ceramic dual-stick incense tray with brass pin sockets."""
import sand3d as s3d

CERAMIC = ("ceramic", "#E8E2D4")
BRASS = ("brass", "#C49C42")


def build():
    # Arched ceramic tray seated at z=0 (220 x 74 x 26)
    tray_profile = s3d.poly([
        (-110, 0),
        (110, 0),
        (110, 14),
        (0, 26),
        (-110, 14),
    ])
    tray = s3d.at(
        s3d.material(s3d.extrude("ceramic_arch_tray", tray_profile, 74), *CERAMIC),
        y=37,
        z=0,
        rx=90,
    )

    # Two brass pin sockets seated on the tray top (z=20..48)
    with s3d.facets(8):
        socket_l = s3d.at(
            s3d.material(s3d.cylinder("brass_socket_left", 16, 28), *BRASS),
            x=-36,
            y=0,
            z=20,
        )
        socket_r = s3d.at(
            s3d.material(s3d.cylinder("brass_socket_right", 16, 28), *BRASS),
            x=36,
            y=0,
            z=20,
        )

    return s3d.assembly("incense_twin_stick_arc", tray, socket_l, socket_r)
