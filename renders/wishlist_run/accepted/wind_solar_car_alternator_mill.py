"""wind_solar_car_alternator_mill — 1250x1100x2650 mm improvised car-alternator desert windmill.

Welded `steel` (#6d4128) rebar tripod tower, salvaged `aluminium` (#9ea4aa) automotive
alternator on a pivot head, 3 carved `pine` (#8c6e4b) propeller blades, and a
license-plate tail vane.
"""
import sand3d as s3d

STEEL = ("steel", "#6d4128")
ALU = ("aluminium", "#9ea4aa")
PINE = ("pine", "#8c6e4b")
PLATE = ("painted_metal", "#d8d4c8")

HUB_Z = 2250
HUB_Y = -120


def build():
    parts = []
    # welded rebar tripod tower (feet at z=0)
    for i, (fx, fy) in enumerate(((0, 480), (-420, -240), (420, -240))):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"rebar_leg_{i}", 60, 60, 2260), x=fx, y=fy, z=0), *STEEL))
    parts.append(s3d.material(
        s3d.at(s3d.box("tower_collar", 500, 500, 60), y=0, z=1100), *STEEL))
    parts.append(s3d.material(
        s3d.at(s3d.box("head_pivot", 120, 120, 120), y=0, z=HUB_Z - 60), *STEEL))

    with s3d.facets(12):
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("alternator_body", 260, 300), ry=90,
                   x=-150, y=HUB_Y, z=HUB_Z), *ALU))
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("alternator_nose", 120, 120), ry=90,
                   x=150, y=HUB_Y, z=HUB_Z), *ALU))
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("prop_hub", 140, 120), ry=90,
                   x=-270, y=HUB_Y, z=HUB_Z), *STEEL))

    # 3 carved pine propeller blades radiating in the YZ plane
    for i in range(3):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"prop_blade_{i}", 30, 90, 480),
                   x=-330, y=HUB_Y, z=HUB_Z + 60, ry=120 * i), *PINE))

    # license-plate tail vane on a boom behind the head
    parts.append(s3d.material(
        s3d.at(s3d.box("tail_boom", 40, 40, 40), y=60, z=HUB_Z - 20), *STEEL))
    parts.append(s3d.material(
        s3d.at(s3d.box("tail_vane", 20, 260, 300), y=340, z=HUB_Z - 150), *PLATE))
    return s3d.assembly("wind_solar_car_alternator_mill", *parts)
