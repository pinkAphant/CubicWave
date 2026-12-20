"""Insulated steel twin-tap jockey-box beer cart on locking casters with brass draft tower."""
import sand3d as s3d

STEEL = ("steel", "#B8C0C8")
BRASS = ("brass", "#D4A83A")
RUBBER = ("rubber", "#22252A")
CHROME = ("chrome", "#D8DEE6")

WIDTH = 1350
DEPTH = 820
HEIGHT = 1280


def build():
    parts = []
    # 4 locking casters at z=0 .. 120
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"caster_wheel_{sx}_{sy}", 120, 48), *RUBBER),
                    x=sx * (WIDTH // 2 - 120),
                    y=sy * (DEPTH // 2 - 120),
                    z=60,
                    rx=90,
                )
                parts.append(wheel)

    # Main insulated steel cart body (1220 x 620 x 720 at z=120 .. 840)
    body = s3d.at(
        s3d.material(s3d.box("jockey_box_body", 1220, 620, 720), *STEEL),
        z=120,
    )
    parts.append(body)

    # Countertop drip tray (1350 x 820 x 40 at z=840 .. 880)
    drip_tray = s3d.at(
        s3d.material(s3d.box("drip_tray", WIDTH, DEPTH, 40), *CHROME),
        z=840,
    )
    parts.append(drip_tray)

    # Twin brass draft towers (z=880 .. 1280)
    with s3d.facets(8):
        for tx in (-260, 260):
            tower = s3d.at(
                s3d.material(s3d.cylinder(f"brass_tower_{tx}", 140, 360), *BRASS),
                x=tx,
                y=80,
                z=880,
            )
            tap = s3d.at(
                s3d.material(s3d.box(f"tap_handle_{tx}", 36, 120, 40), *BRASS),
                x=tx,
                y=-40,
                z=1120,
            )
            parts.extend([tower, tap])

    return s3d.assembly("ev_concession_cart_keg_jockey_box_cart", *parts)
