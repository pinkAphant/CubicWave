"""Lootable vented steel disc brake rotor paired with red twin-piston caliper."""
import sand3d as s3d

STEEL = ("brushed_steel", "#BCC4CC")
HUB = ("steel", "#586068")
CRIMSON = ("painted_metal", "#CC2824")


def build():
    parts = []
    # Machined circular brake rotor disc (d=320, t=28 mm, facets(16)) standing upright (rx=90 centers Z at z=170)
    with s3d.facets(16):
        rotor = s3d.at(
            s3d.material(s3d.cylinder("brake_rotor_disc", 320, 28), *STEEL),
            y=14,
            z=170,
            rx=90,
        )
        # Stepped center top-hat hub
        top_hat = s3d.at(
            s3d.material(s3d.cylinder("brake_rotor_hat", 150, 54), *HUB),
            y=-14,
            z=170,
            rx=90,
        )
        parts.extend([rotor, top_hat])

    # Crimson twin-piston caliper saddle clamping the +X edge (reaching x=+180, z=0..340, total Y=140)
    caliper_body = s3d.at(
        s3d.material(s3d.box("brake_caliper_saddle", 76, 140, 150), *CRIMSON),
        x=142,
        z=95,
    )
    caliper_base_pad = s3d.at(
        s3d.material(s3d.box("brake_caliper_foot", 68, 120, 100), *CRIMSON),
        x=142,
        z=0,
    )
    caliper_top = s3d.at(
        s3d.material(s3d.box("brake_caliper_top", 56, 100, 95), *CRIMSON),
        x=142,
        z=245,
    )
    parts.extend([caliper_body, caliper_base_pad, caliper_top])

    return s3d.assembly("garage_spare_brake_rotor", *parts)
