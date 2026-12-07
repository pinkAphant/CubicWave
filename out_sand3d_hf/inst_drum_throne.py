"""Padded drummer throne stool with swivel seat."""
import math
import sand3d as s3d

CHROME = ("chrome", "#D4D9DF")
RUBBER = ("rubber", "#23262A")
LEATHER = ("leather", "#26292E")


def build():
    parts = []
    with s3d.facets(4):
        for i, deg in enumerate((45, 165, 285)):
            rad = math.radians(deg)
            fx = round(252 * math.cos(rad))
            fy = round(252 * math.sin(rad))
            foot = s3d.at(
                s3d.material(s3d.cylinder(f"rubber_foot_{i}", 38, 22), *RUBBER),
                x=fx,
                y=fy,
                z=0,
            )
            leg = s3d.material(
                s3d.loft(
                    f"tripod_leg_{i}",
                    s3d.at(s3d.circle(16), x=fx, y=fy, z=16),
                    s3d.at(s3d.circle(16), x=0, y=0, z=196 + i * 6),
                ),
                *CHROME,
            )
            brace = s3d.material(
                s3d.loft(
                    f"leg_brace_{i}",
                    s3d.at(s3d.circle(14), x=round(0.5 * fx), y=round(0.5 * fy), z=100 + i * 5),
                    s3d.at(s3d.circle(14), x=0, y=0, z=150 + i * 5),
                ),
                *CHROME,
            )
            parts.extend([foot, leg, brace])

    with s3d.facets(12):
        collar = s3d.at(
            s3d.material(s3d.cylinder("tripod_collar", 44, 42), *CHROME),
            z=180,
        )
        spindle = s3d.at(
            s3d.material(s3d.cylinder("threaded_spindle", 28, 308), *CHROME),
            z=140,
        )
        seat = s3d.at(
            s3d.material(s3d.cylinder("padded_seat", 330, 92), *LEATHER),
            z=448,
        )
    parts.extend([collar, spindle])

    swivel_joint = s3d.joint(
        "seat_swivel",
        seat,
        on=s3d.bbox(spindle, "+Z"),
        kind="revolute",
        axis="Z",
        range=(0, 360),
    )

    return s3d.assembly("inst_drum_throne", *parts, swivel_joint)
