"""Wheeled oxy-acetylene welding tank cart with twin regulators."""
import sand3d as s3d

STEEL = ("steel", "#383C42")
OXY_GREEN = ("painted_metal", "#2E6E46")
ACET_MAROON = ("painted_metal", "#8C2824")
BRASS = ("brass", "#C49A42")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Two-wheel hand truck base at z=0
    for side, sx in [("left", -280), ("right", 280)]:
        with s3d.facets(12):
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"cart_wheel_{side}", 220, 48), *RUBBER),
                x=sx - 24,
                y=180,
                z=110,
                ry=90,
            )
            parts.append(wheel)

    base_plate = s3d.at(s3d.material(s3d.box("cart_base_plate", 560, 420, 24), *STEEL), z=110)
    parts.append(base_plate)

    # Upright handle frame
    for side, sx in [("left", -260), ("right", 260)]:
        upright = s3d.at(s3d.material(s3d.box(f"handle_upright_{side}", 28, 28, 1046), *STEEL), x=sx, y=180, z=134)
        parts.append(upright)
    handle_bar = s3d.at(s3d.material(s3d.box("handle_crossbar", 548, 28, 28), *STEEL), y=180, z=1152)
    parts.append(handle_bar)

    # Tall green oxygen cylinder + shorter maroon acetylene tank
    with s3d.facets(16):
        oxy_tank = s3d.at(s3d.material(s3d.cylinder("oxygen_tank", 180, 820), *OXY_GREEN), x=-110, y=-40, z=134)
        acet_tank = s3d.at(s3d.material(s3d.cylinder("acetylene_tank", 160, 620), *ACET_MAROON), x=110, y=-40, z=134)
        parts.extend([oxy_tank, acet_tank])

    # Twin brass gauge regulators
    for name, sx, h in [("oxy_regulator", -110, 954), ("acet_regulator", 110, 754)]:
        reg = s3d.at(s3d.material(s3d.box(name, 64, 64, 56), *BRASS), x=sx, y=-40, z=h)
        parts.append(reg)

    return s3d.assembly("welding_oxy_acetylene_cart", *parts)
