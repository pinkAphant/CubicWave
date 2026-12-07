"""C12 3m inclined warehouse mezzanine belt conveyor."""
import math
import sand3d as s3d

STEEL = ("steel", "#3A4048")
RUBBER = ("rubber", "#1E2024")
MOTOR = ("painted_metal", "#2E5470")


def build():
    parts = []

    # Sloped steel side bed climbing from z=820 at x=-1500 to z=2100 at x=+1500
    # Bed length = 3000 / cos(23.1) = 3262 mm; to keep X within ±1500, use 3000 mm bed centered at x=0
    slope_deg = 23
    slope_rad = math.radians(slope_deg)
    bed_len = 3200

    for side, sy in (("front", -386), ("rear", 386)):
        rail = s3d.at(
            s3d.material(s3d.box(f"conveyor_side_rail_{side}", bed_len, 48, 140), *STEEL),
            x=0,
            y=sy,
            z=1346,
            ry=-slope_deg,
        )
        parts.append(rail)

    belt = s3d.at(
        s3d.material(s3d.box("rubber_grip_belt", bed_len - 40, 724, 40), *RUBBER),
        x=0,
        y=0,
        z=1426,
        ry=-slope_deg,
    )
    parts.append(belt)

    # 12 raised rubber chevron slats along belt
    for i in range(12):
        frac = -0.45 + 0.90 * (i / 11.0)
        sx = round(frac * bed_len * math.cos(slope_rad))
        sz = 1466 + round(frac * bed_len * math.sin(slope_rad))
        cleat = s3d.at(
            s3d.material(s3d.box(f"belt_cleat_{i}", 24, 700, 18), *RUBBER),
            x=sx,
            y=0,
            z=sz,
            ry=-slope_deg,
        )
        parts.append(cleat)

    # Graduated dark steel truss legs seated at z=0
    for l_idx, (lx, lh) in enumerate(((-1280, 920), (0, 1420), (1280, 1920))):
        for side, sy in (("f", -386), ("r", 386)):
            leg = s3d.at(
                s3d.material(s3d.box(f"truss_leg_{l_idx}_{side}", 56, 48, lh), *STEEL),
                x=lx,
                y=sy,
                z=0,
            )
            parts.append(leg)
        cross = s3d.at(
            s3d.material(s3d.box(f"truss_cross_{l_idx}", 48, 724, 48), *STEEL),
            x=lx,
            y=0,
            z=240,
        )
        parts.append(cross)

    # Underside electric gearbox motor
    with s3d.facets(8):
        motor = s3d.at(
            s3d.material(s3d.cylinder("gearbox_motor", 200, 760), *MOTOR),
            x=1280,
            y=380,
            z=1820,
            rx=90,
        )
        parts.append(motor)

    return s3d.assembly("ind_conveyor_incline_3m", *parts)
