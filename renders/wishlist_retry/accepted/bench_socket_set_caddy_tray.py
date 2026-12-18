"""3/8-inch chrome socket rail organizer tray with sixteen sockets and ratchet."""
import sand3d as s3d

TRAY_W = 440
TRAY_D = 260
TRAY_H = 70
PLASTIC = ("plastic", "#242628")
CHROME = ("chrome", "#cfd6dc")


def build():
    parts = []
    # Hollowed organizer tray seated at z=0
    tray_outer = s3d.at(s3d.material(s3d.box("socket_tray_outer", TRAY_W, TRAY_D, TRAY_H), *PLASTIC), z=0)
    tray_cav = s3d.at(s3d.box("socket_tray_cav", TRAY_W - 20, TRAY_D - 20, TRAY_H - 12), z=12)
    tray = s3d.cut(tray_outer, tray_cav)
    parts.append(tray)

    # Sixteen graduated chrome sockets in two rows
    with s3d.facets(8):
        for i in range(8):
            sx = -175 + i * 50
            for j, sy in enumerate((-65, 65)):
                sock = s3d.at(
                    s3d.material(s3d.cylinder(f"socket_{i}_{j}", 28, 48), *CHROME),
                    x=sx,
                    y=sy,
                    z=12,
                )
                parts.append(sock)

        # Pear-head ratchet handle lying across front of tray
        ratchet_head = s3d.at(
            s3d.material(s3d.cylinder("ratchet_pear_head", 44, 24), *CHROME),
            x=-120,
            y=-95,
            z=46,
            ry=90,
        )
        ratchet_handle = s3d.at(
            s3d.material(s3d.box("ratchet_handle", 180, 16, 10), *CHROME),
            x=-10,
            y=-95,
            z=52,
        )
        parts.extend([ratchet_head, ratchet_handle])

    return s3d.assembly("bench_socket_set_caddy_tray", *parts)
