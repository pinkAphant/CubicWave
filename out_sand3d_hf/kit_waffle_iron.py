"""Clamshell chrome round countertop waffle maker with hinged upper lid."""
import sand3d as s3d

BODY_DIA = 250
CHROME = ("chrome", "#D6DBE1")
RUBBER = ("rubber", "#23262A")
DARK_STEEL = ("steel", "#34373D")
PLASTIC = ("plastic", "#23262A")
AMBER = ("light", "#FFB840")


def build():
    parts = []
    with s3d.facets(8):
        for name, fx, fy in [
            ("foot_fl", -72, -72),
            ("foot_fr", 72, -72),
            ("foot_bl", -72, 72),
            ("foot_br", 72, 72),
        ]:
            parts.append(
                s3d.at(s3d.material(s3d.cylinder(name, 26, 12), *RUBBER), x=fx, y=fy, z=0)
            )

    with s3d.facets(12):
        lower_housing = s3d.at(
            s3d.material(s3d.cylinder("lower_housing", BODY_DIA, 44), *CHROME),
            z=12,
        )
        waffle_grid = s3d.at(
            s3d.material(s3d.cylinder("lower_waffle_grid", BODY_DIA - 28, 12), *DARK_STEEL),
            z=50,
        )
        parts.extend([lower_housing, waffle_grid])

    hinge_block = s3d.at(
        s3d.material(s3d.box("rear_hinge_block", 70, 26, 46), *PLASTIC),
        y=124, z=28,
    )
    ready_light = s3d.at(
        s3d.material(s3d.box("ready_light", 18, 12, 10), *AMBER),
        x=48, y=-120, z=28,
    )
    parts.extend([hinge_block, ready_light])

    with s3d.facets(12):
        upper_rim = s3d.at(
            s3d.material(s3d.cylinder("upper_lid_rim", BODY_DIA, 24), *CHROME),
            z=62,
        )
        upper_dome = s3d.at(
            s3d.material(s3d.dome("upper_lid_dome", BODY_DIA - 14, 34), *CHROME),
            z=86,
        )
    front_handle = s3d.at(
        s3d.material(s3d.box("front_cool_handle", 110, 32, 16), *PLASTIC),
        y=-128, z=66,
    )
    lid_group = s3d.group("upper_lid_group", upper_rim, upper_dome, front_handle)

    s3d.joint(
        "top_lid_hinge",
        lid_group,
        on=s3d.bbox(hinge_block, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 95),
    )
    return s3d.assembly("kit_waffle_iron", *parts, lid_group)
