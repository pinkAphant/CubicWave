"""Pole-mounted dual-axis solar tracker array with 2x2 panel grid."""
import sand3d as s3d

CONCRETE = ("concrete", "#969288")
STEEL = ("steel", "#4C5056")
GLASS = ("glass", "#1E324A")
FRAME = ("aluminium", "#B8C0C8")


def build():
    parts = []
    # Concrete footing pad seated at z=0
    footing = s3d.at(s3d.material(s3d.box("tracker_footing", 620, 620, 220), *CONCRETE), z=0)
    parts.append(footing)

    with s3d.facets(12):
        pedestal = s3d.at(s3d.material(s3d.cylinder("tracker_pedestal", 160, 1180), *STEEL), z=220)
        parts.append(pedestal)

    # Slew-drive actuator box on pedestal
    actuator = s3d.at(s3d.material(s3d.box("slew_actuator", 260, 220, 240), *STEEL), z=680)
    parts.append(actuator)

    # Tilted 2x2 grid of solar panels (1850 x 1400)
    for px in (-460, 460):
        for py in (-340, 340):
            frame = s3d.at(
                s3d.material(s3d.box(f"panel_frame_{px}_{py}", 890, 640, 44), *FRAME),
                x=px,
                y=py,
                z=1420,
                rx=22,
            )
            glass = s3d.at(
                s3d.material(s3d.box(f"panel_glass_{px}_{py}", 850, 600, 24), *GLASS),
                x=px,
                y=py,
                z=1456,
                rx=22,
            )
            parts.extend([frame, glass])

    return s3d.assembly("wind_solar_dual_axis_tracker", *parts)
