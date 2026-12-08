"""Stylized low-poly artificial snow cannon with tripod and flared foam sock nozzle."""
import sand3d as s3d

METAL = ("painted_metal", "#DCE2E8")
SOCK = ("plastic", "#3888C8")
DARK = ("painted_metal", "#2A2E34")


def build():
    parts = []
    with s3d.facets(8):
        # 3-legged tripod base seated at z=0
        for i, (lx, ly) in enumerate(((-220, -220), (220, -220), (0, 240))):
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_leg_{i}", 32, 760), *DARK),
                x=lx,
                y=ly,
                z=0,
            )
            parts.append(leg)

        hub = s3d.at(s3d.material(s3d.cylinder("tripod_hub", 140, 120), *DARK), z=720)
        parts.append(hub)

        # Snow cannon body + flared foam sock nozzle
        cannon_body = s3d.at(
            s3d.material(s3d.cylinder("snow_cannon_body", 220, 420), *METAL),
            y=160,
            z=920,
            rx=90,
        )
        sock_nozzle = s3d.at(
            s3d.material(s3d.cone("foam_sock_nozzle", 220, 360, d2=340), *SOCK),
            y=-240,
            z=920,
            rx=90,
        )
        parts.extend([cannon_body, sock_nozzle])

    return s3d.assembly("ev_confetti_fog_snow_machine_blower", *parts)
