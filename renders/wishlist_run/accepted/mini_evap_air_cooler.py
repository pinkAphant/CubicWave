"""Cube-shaped desktop USB evaporative mini air cooler."""
import sand3d as s3d

WHITE = ("plastic", "#EAECEF")
SLATE = ("painted_metal", "#38424E")
CYAN = ("light", "#54D8FF")
WATER = ("glass", "#88D8F0")


def build():
    parts = []
    # Main hollowed white plastic cube (155 x 155 x 155 at z=0)
    outer = s3d.at(s3d.material(s3d.box("cooler_outer", 155, 155, 155), *WHITE), z=0)
    inner = s3d.at(s3d.box("cooler_inner", 135, 135, 135), z=10)
    parts.append(s3d.cut(outer, inner))

    # Front louvered vents (proud on -Y face)
    for i in range(4):
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"front_louver_{i}", 115, 10, 12), *SLATE),
                x=0,
                y=-76,
                z=32 + i * 24,
            )
        )

    # Side water-tank window on +X face
    parts.append(
        s3d.at(
            s3d.material(s3d.box("water_tank_window", 10, 72, 88), *WATER),
            x=76,
            y=0,
            z=34,
        )
    )

    # Top glowing cyan USB-C exhaust ring (z=155..165)
    with s3d.facets(8):
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("top_exhaust_glow", 96, 10), *CYAN),
                x=0,
                y=0,
                z=155,
            )
        )

    return s3d.assembly("mini_evap_air_cooler", *parts)
