"""16-inch acoustic crash cymbal on a straight chrome tripod stand."""
import math
import sand3d as s3d

CHROME = ("chrome", "#D4D9DF")
RUBBER = ("rubber", "#1C1E22")
BRASS = ("brass", "#DFB44D")


def build():
    parts = []

    with s3d.facets(6):
        # Wide braced chrome tripod legs with black rubber feet at z=0 (520 x 520 mm)
        for i, (angle, rad_r, leg_l) in enumerate(((0, 311, 333), (112, 269, 291), (248, 269, 291))):
            rad = math.radians(angle)
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_leg_{i}", 16, leg_l), *CHROME),
                x=-rad_r * math.sin(rad),
                y=rad_r * math.cos(rad),
                z=0,
                rx=68,
                rz=angle,
            )
            foot = s3d.at(
                s3d.material(s3d.cylinder(f"rubber_foot_{i}", 22, 22), *RUBBER),
                x=-rad_r * math.sin(rad),
                y=rad_r * math.cos(rad),
                z=0,
            )
            parts.extend([leg, foot])

        hub = s3d.at(
            s3d.material(s3d.cylinder("tripod_hub", 38, 64), *CHROME),
            x=0,
            y=0,
            z=85,
        )
        lower_post = s3d.at(
            s3d.material(s3d.cylinder("lower_post", 24, 580), *CHROME),
            x=0,
            y=0,
            z=140,
        )
        clutch = s3d.at(
            s3d.material(s3d.cylinder("tier_clutch", 34, 42), *RUBBER),
            x=0,
            y=0,
            z=710,
        )
        upper_post = s3d.at(
            s3d.material(s3d.cylinder("upper_post", 18, 470), *CHROME),
            x=0,
            y=0,
            z=740,
        )
        tilter = s3d.at(
            s3d.material(s3d.cylinder("felt_tilter", 32, 34), *RUBBER),
            x=0,
            y=0,
            z=1185,
            rx=14,
        )
        parts.extend([hub, lower_post, clutch, upper_post, tilter])

    # Gently domed 410 mm dia chunky brass crash cymbal tilted 14 deg
    with s3d.facets(12):
        cymbal = s3d.at(
            s3d.material(s3d.cone("crash_cymbal", 410, 14, d2=380), *BRASS),
            x=0,
            y=0,
            z=1195,
            rx=14,
        )
        bell = s3d.at(
            s3d.material(s3d.dome("cymbal_bell", 110, 26), *BRASS),
            x=0,
            y=-4,
            z=1205,
            rx=14,
        )
        parts.extend([cymbal, bell])

    return s3d.assembly("inst_cymbal_crash_stand", *parts)
