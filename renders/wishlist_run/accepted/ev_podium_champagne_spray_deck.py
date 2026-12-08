"""Stylized low-poly 3-place podium with rear sponsor wall, front guardrail, and champagne bottle."""
import sand3d as s3d

BLUE = ("painted_metal", "#225898")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#3A6838")
GOLD = ("brass", "#D8A84E")
SILVER = ("brushed_steel", "#C4CCD4")


def build():
    parts = []
    # Base platform (2100 x 1150 x 120 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("podium_base", 2100, 1150, 120), *BLUE), z=0))

    # 3-place stepped podium blocks (1st, 2nd, 3rd)
    parts.append(s3d.at(s3d.material(s3d.box("step_1st", 620, 720, 480), *BLUE), x=-620, y=60, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("step_2nd", 620, 720, 320), *BLUE), x=0, y=60, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("step_3rd", 620, 720, 180), *BLUE), x=620, y=60, z=120))

    # Rear sponsor wall (2100 x 80 x 800 at z=120 -> top z=920)
    parts.append(s3d.at(s3d.material(s3d.box("sponsor_wall", 2100, 80, 800), *BLUE), y=535, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("sponsor_gold_band", 1940, 20, 140), *GOLD), y=486, z=520))

    # Front guardrail posts + rail
    for px in (-980, 980):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_post_{px}", 40, 40, 260), *STEEL), x=px, y=-535, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("front_guardrail", 2020, 36, 36), *STEEL), y=-535, z=344))

    # Stylized glass magnum champagne bottle on 1st place step
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("champagne_bottle", 140, 340), *GLASS), x=-620, y=-120, z=600))
        parts.append(s3d.at(s3d.material(s3d.cone("champagne_neck", 140, 120, d2=48), *GLASS), x=-620, y=-120, z=940))
        parts.append(s3d.at(s3d.material(s3d.cylinder("champagne_cap", 54, 40), *GOLD), x=-620, y=-120, z=1060))

    return s3d.assembly("ev_podium_champagne_spray_deck", *parts)
