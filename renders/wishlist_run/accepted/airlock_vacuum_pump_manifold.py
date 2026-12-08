"""Rotary-vane airlock vacuum pump skid with finned motor, manifold, and sight glass."""
import sand3d as s3d

STEEL = ("steel", "#383C42")
BLUE = ("painted_metal", "#385A78")
GLASS = ("glass", "#D8EEF4")
BRASS = ("brass", "#C49A42")

W, D, H = 780, 560, 880


def build():
    parts = []
    # Vibration-isolated steel tray at z=0..40
    tray = s3d.at(s3d.material(s3d.box("pump_tray", W, D, 40), *STEEL), z=0)
    parts.append(tray)

    # Finned painted_metal motor on left (x=-220)
    motor = s3d.at(s3d.material(s3d.box("motor_body", 260, 260, 260), *BLUE), x=-220, z=120)
    parts.append(motor)
    for i in range(5):
        fin = s3d.at(s3d.material(s3d.box(f"motor_fin_{i}", 280, 280, 16), *BLUE), x=-220, z=160 + i * 44)
        parts.append(fin)

    # Cast-iron pump head on right (x=+160)
    with s3d.facets(16):
        pump_head = s3d.at(s3d.material(s3d.cylinder("pump_head", 220, 280), *STEEL), x=160, z=120)
        parts.append(pump_head)

        # Brass manifold pipe rising to z=880
        manifold = s3d.at(s3d.material(s3d.cylinder("brass_manifold", 48, 480), *BRASS), x=160, z=400)
        parts.append(manifold)

        # Glass oil sight-glass on pump head front
        sight = s3d.at(s3d.material(s3d.cylinder("oil_sight_glass", 64, 120), *GLASS), x=160, y=-110, z=200, rx=90)
        parts.append(sight)

    return s3d.assembly("airlock_vacuum_pump_manifold", *parts)
