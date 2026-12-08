"""Lead-shielded airport baggage X-ray scanner tunnel with conveyor belts and X-ray beacon."""
import sand3d as s3d

CREAM = ("painted_metal", "#C6BFB0")
DARK_STEEL = ("steel", "#363C42")
BELT = ("rubber", "#2A2D32")
CURTAIN = ("rubber", "#222426")
BEACON = ("light", "#FF3828")

W, D, H = 1050, 2150, 1320


def build():
    parts = []
    # Front & rear conveyor legs (z=0..760)
    for side, sy in [("front", -1), ("rear", 1)]:
        for sx in (-1, 1):
            leg = s3d.at(
                s3d.material(s3d.box(f"conv_leg_{side}_{sx}", 56, 56, 760), *DARK_STEEL),
                x=sx * 440,
                y=sy * 920,
                z=0,
            )
            parts.append(leg)

    # Front & rear rubber roller conveyor belts (z=760..840)
    for side, sy in [("front", -1), ("rear", 1)]:
        belt = s3d.at(
            s3d.material(s3d.box(f"conv_belt_{side}", 860, 260, 80), *BELT),
            x=0,
            y=sy * 920,
            z=760,
        )
        parts.append(belt)

    # Central lead-shielded X-ray tunnel (z=760..1320)
    tunnel_base = s3d.at(
        s3d.material(s3d.box("xray_tunnel_base", W, 1620, 120), *CREAM),
        x=0,
        y=0,
        z=760,
    )
    tunnel_roof = s3d.at(
        s3d.material(s3d.box("xray_tunnel_roof", W, 1620, 120), *CREAM),
        x=0,
        y=0,
        z=1200,
    )
    parts.extend([tunnel_base, tunnel_roof])

    for side, sx in [("left", -1), ("right", 1)]:
        wall = s3d.at(
            s3d.material(s3d.box(f"xray_tunnel_wall_{side}", 120, 1620, 320), *CREAM),
            x=sx * 465,
            y=0,
            z=880,
        )
        parts.append(wall)

    # Hanging lead-vinyl strip curtains inside tunnel
    for i in range(6):
        strip = s3d.at(
            s3d.material(s3d.box(f"lead_curtain_strip_{i}", 780, 16, 320), *CURTAIN),
            x=0,
            y=-680 + i * 272,
            z=880,
        )
        parts.append(strip)

    # Top X-ray beacon
    with s3d.facets(12):
        beacon = s3d.at(
            s3d.material(s3d.cylinder("xray_beacon", 90, 110), *BEACON),
            x=0,
            y=0,
            z=1210,
        )
        parts.append(beacon)

    return s3d.assembly("security_baggage_xray_tunnel", *parts)
