"""Rolling 5-caster chrome medical exam doctor stool (480x480x560mm)."""
import math
import sand3d as s3d

CHROME = ("chrome", "#D4DCE2")
RUBBER = ("rubber", "#22252A")
LEATHER = ("leather", "#366A94")


def build():
    parts = []
    # 5-star chrome spider leg base + 5 black rubber casters (spanning ~480x480)
    with s3d.facets(8):
        hub = s3d.at(s3d.material(s3d.cylinder("base_hub", 76, 48), *CHROME), x=0, y=0, z=54)
        pneumatic = s3d.at(s3d.material(s3d.cylinder("pneumatic_cylinder", 44, 360), *CHROME), x=0, y=0, z=102)
        parts.extend([hub, pneumatic])

        for i in range(5):
            deg = i * 72 + 9
            rad = math.radians(deg)
            cx = 226 * math.cos(rad)
            cy = 226 * math.sin(rad)
            caster = s3d.at(s3d.material(s3d.cylinder(f"caster_{i+1}", 54, 56), *RUBBER), x=cx, y=cy, z=0)
            # Leg starts outside hub (r=34..228) so legs never overlap at (0,0)
            leg = s3d.at(
                s3d.material(s3d.box(f"spider_leg_{i+1}", 194, 24, 24), *CHROME),
                x=131 * math.cos(rad),
                y=131 * math.sin(rad),
                z=56,
                rz=deg,
            )
            parts.extend([caster, leg])

    seat_plate = s3d.at(s3d.material(s3d.box("under_seat_plate", 180, 180, 20), *RUBBER), x=0, y=0, z=454)
    lever = s3d.at(s3d.material(s3d.box("height_lever", 120, 18, 12), *RUBBER), x=110, y=0, z=458)
    with s3d.facets(14):
        cushion = s3d.at(s3d.material(s3d.cylinder("leather_seat_cushion", 360, 90), *LEATHER), x=0, y=0, z=470)

    seat_grp = s3d.group("stool_swivel_group", seat_plate, lever, cushion)
    s3d.joint(
        "stool_swivel",
        seat_grp,
        on=s3d.bbox(pneumatic, "+Z"),
        kind="revolute",
        axis="Z",
        range=(-180, 180),
    )

    return s3d.assembly("clinic_doctor_stool", *parts, seat_grp)
