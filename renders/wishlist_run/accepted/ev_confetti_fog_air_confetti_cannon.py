"""Stylized low-poly wheeled stadium confetti launcher with 160 mm barrel."""
import sand3d as s3d

STEEL = ("steel", "#2E3238")
ALU = ("aluminium", "#C8D0D8")
GAUGE = ("brass", "#D8A84E")
TANK = ("painted_metal", "#3A68A8")
RUBBER = ("rubber", "#1E2024")

WIDTH = 680
DEPTH = 920
HEIGHT = 1250


def build():
    parts = []
    # Wheeled steel chassis (680 x 920 x 120 at z=0)
    chassis = s3d.at(s3d.material(s3d.box("launcher_chassis", WIDTH, DEPTH, 120), *STEEL), z=0)
    parts.append(chassis)

    # 4 rubber caster wheels (d=120, z=0..120)
    with s3d.facets(8):
        for wx in (-280, 280):
            for wy in (-340, 340):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"caster_wheel_{wx}_{wy}", 120, 60), *RUBBER),
                    x=wx - 30,
                    y=wy,
                    z=60,
                    ry=90,
                )
                parts.append(wheel)

    # Vertical steel pedestal column (z=120..620)
    pedestal = s3d.at(s3d.material(s3d.box("launcher_pedestal", 220, 220, 500), *STEEL), z=120)
    parts.append(pedestal)

    # Horizontal air tank (d=220, y=-320..+320, z=220..440)
    with s3d.facets(12):
        tank = s3d.at(
            s3d.material(s3d.cylinder("compressed_air_tank", 220, 640), *TANK),
            x=-110,
            y=320,
            z=330,
            rx=90,
        )
        parts.append(tank)

    # Angled launcher housing + 160 mm aluminium barrel (top at z=1250)
    housing = s3d.at(s3d.material(s3d.box("launcher_housing", 260, 260, 260), *STEEL), z=620)
    parts.append(housing)

    with s3d.facets(12):
        barrel = s3d.at(
            s3d.material(s3d.cylinder("confetti_barrel", 160, 420), *ALU),
            x=0,
            y=120,
            z=750,
            rx=-35,
        )
        muzzle = s3d.at(
            s3d.material(s3d.cylinder("barrel_muzzle_ring", 180, 40), *ALU),
            x=0,
            y=340,
            z=1050,
            rx=-35,
        )
        parts.extend([barrel, muzzle])

    # Brass pressure gauge on front of pedestal
    gauge = s3d.at(
        s3d.material(s3d.box("pressure_gauge", 80, 40, 80), *GAUGE),
        x=0,
        y=-130,
        z=420,
    )
    parts.append(gauge)

    return s3d.assembly("ev_confetti_fog_air_confetti_cannon", *parts)
