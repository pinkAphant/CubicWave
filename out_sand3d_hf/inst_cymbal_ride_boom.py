"""20-inch heavy acoustic ride cymbal on an angled chrome counterweight boom stand."""
import math
import sand3d as s3d

CHROME = ("chrome", "#D4D9DF")
RUBBER = ("rubber", "#1C1E22")
BRASS = ("brass", "#D4A642")


def build():
    parts = []

    with s3d.facets(6):
        # Double-braced tripod stand at z=0 (540 mm wide)
        for i in range(3):
            angle = i * 120
            rad = math.radians(angle)
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_leg_{i}", 18, 296), *CHROME),
                x=-274 * math.sin(rad),
                y=274 * math.cos(rad),
                z=0,
                rx=68,
                rz=angle,
            )
            foot = s3d.at(
                s3d.material(s3d.cylinder(f"rubber_foot_{i}", 24, 22), *RUBBER),
                x=-274 * math.sin(rad),
                y=274 * math.cos(rad),
                z=0,
            )
            parts.extend([leg, foot])

        hub = s3d.at(
            s3d.material(s3d.cylinder("tripod_hub", 42, 68), *CHROME),
            x=0,
            y=0,
            z=90,
        )
        lower_post = s3d.at(
            s3d.material(s3d.cylinder("lower_post", 24, 580), *CHROME),
            x=0,
            y=0,
            z=145,
        )
        upper_post = s3d.at(
            s3d.material(s3d.cylinder("upper_post", 20, 422), *CHROME),
            x=0,
            y=0,
            z=710,
        )
        boom_clamp = s3d.at(
            s3d.material(s3d.cylinder("boom_clamp", 40, 44), *RUBBER),
            x=-22,
            y=0,
            z=1122,
            ry=90,
        )
        # Angled boom rod with rear rubber balance knob
        boom_rod = s3d.at(
            s3d.material(s3d.cylinder("boom_rod", 16, 400), *CHROME),
            x=-110,
            y=0,
            z=1077,
            ry=62,
        )
        counterweight = s3d.at(
            s3d.material(s3d.cylinder("counterweight_knob", 38, 56), *RUBBER),
            x=-127,
            y=0,
            z=1066,
            ry=62,
        )
        tilter = s3d.at(
            s3d.material(s3d.cylinder("cymbal_tilter", 32, 72), *RUBBER),
            x=170,
            y=0,
            z=1215,
        )
        parts.extend([hub, lower_post, upper_post, boom_clamp, boom_rod, counterweight, tilter])

    # Broad 510 mm dia chunky brass ride cymbal with pronounced bell dome (680 x 540 x 1340)
    with s3d.facets(12):
        cymbal = s3d.at(
            s3d.material(s3d.cone("ride_cymbal", 510, 16, d2=470), *BRASS),
            x=180,
            y=0,
            z=1277,
            ry=-10,
        )
        bell = s3d.at(
            s3d.material(s3d.dome("ride_cymbal_bell", 135, 34), *BRASS),
            x=180,
            y=0,
            z=1290,
            ry=-10,
        )
        parts.extend([cymbal, bell])

    return s3d.assembly("inst_cymbal_ride_boom", *parts)
