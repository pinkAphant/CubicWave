"""Hinged ceramic hair straightener lying flat with floating plates and temp LED."""
import sand3d as s3d

PLASTIC = ("plastic", "#282A2E")
CERAMIC = ("ceramic", "#E6B44C")
LED = ("light", "#42D8FF")


def build():
    parts = []
    # Lower arm seated flush at z=0
    lower_arm = s3d.at(
        s3d.material(s3d.box("lower_arm", 275, 42, 14), *PLASTIC),
        z=0,
    )
    lower_plate = s3d.at(
        s3d.material(s3d.box("lower_ceramic_plate", 220, 32, 10), *CERAMIC),
        x=12,
        z=14,
    )
    parts.extend([lower_arm, lower_plate])

    # Upper arm hinged at -X end (x=-137)
    upper_arm = s3d.at(
        s3d.material(s3d.box("upper_arm", 275, 42, 14), *PLASTIC),
        z=24,
    )
    upper_plate = s3d.at(
        s3d.material(s3d.box("upper_ceramic_plate", 220, 32, 10), *CERAMIC),
        x=12,
        z=20,
    )
    upper_grp = s3d.group("upper_arm_group", upper_arm, upper_plate)
    s3d.joint(
        "flat_iron_hinge",
        upper_grp,
        on=s3d.bbox(lower_arm, "-X-Z"),
        kind="revolute",
        axis="Y",
        range=(0, 35),
    )
    parts.append(upper_grp)

    # Temp LED on top of upper arm
    with s3d.facets(6):
        led = s3d.at(
            s3d.material(s3d.cylinder("temp_led", 10, 8), *LED),
            x=118,
            z=38,
        )
        parts.append(led)

    return s3d.assembly("flat_iron_straightener", *parts)
