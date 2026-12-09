"""3/8-inch chrome socket rail organizer tray with sixteen sockets and a ratchet."""
import sand3d as s3d

TRAY_W = 440
TRAY_D = 260
TRAY_H = 70
WALL_T = 14
FLOOR_T = 12

PLASTIC = ("plastic", "#242628")
CHROME = ("chrome", "#cfd6dc")


def build():
    parts = []
    # Hollowed organizer tray seated at z=0
    outer_tray = s3d.at(
        s3d.material(s3d.box("socket_tray_outer", TRAY_W, TRAY_D, TRAY_H), *PLASTIC),
        z=0,
    )
    inner_cut = s3d.at(
        s3d.box("socket_tray_cavity", TRAY_W - 2 * WALL_T, TRAY_D - 2 * WALL_T, TRAY_H - FLOOR_T),
        z=FLOOR_T,
    )
    tray = s3d.cut(outer_tray, inner_cut)
    parts.append(tray)

    # Sixteen graduated chrome sockets in two rows of eight
    with s3d.facets(8):
        for row_idx, sy in enumerate((-55, 55)):
            for col_idx in range(8):
                sx = -168 + col_idx * 48
                dia = 22 + col_idx * 2
                sock = s3d.at(
                    s3d.material(s3d.cylinder(f"socket_{row_idx}_{col_idx}", dia, 48), *CHROME),
                    x=sx,
                    y=sy,
                    z=FLOOR_T,
                )
                parts.append(sock)

    # Pear-head ratchet handle resting on top of tray rim
    with s3d.facets(8):
        ratchet_head = s3d.at(
            s3d.material(s3d.cylinder("ratchet_pear_head", 44, 22), *CHROME),
            x=-140,
            y=-95,
            z=TRAY_H - 22,
        )
        ratchet_handle = s3d.at(
            s3d.material(s3d.box("ratchet_chrome_handle", 220, 18, 14), *CHROME),
            x=-15,
            y=-95,
            z=TRAY_H - 14,
        )
        parts.extend([ratchet_head, ratchet_handle])

    return s3d.assembly("bench_socket_set_caddy_tray", *parts)
