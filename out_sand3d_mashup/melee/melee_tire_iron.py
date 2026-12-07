"""Tire Iron (1H) — forged octagonal lug wrench with cranked S-shaft and hex socket ported from threejs-khr-melee, ~620 mm tall, seated at z=0."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C2CC")
DARK_STEEL = ("steel", "#3F4B59")
GRIP = ("rubber", "#2E3033")
WRAP = ("rubber", "#1C1E21")


def build():
    parts = []
    # Parameters in mm (from MELEE_PRESETS['tire_iron'])
    grip_len = 200.0
    grip_r = 18.0
    grip_ribs = 3
    blade_len = 380.0

    with s3d.facets(8):
        # End butt cap seated at z=0
        butt = s3d.material(
            s3d.cone("pommel_butt_cap", grip_r * 1.84, 10.0, d2=grip_r * 2.14),
            *DARK_STEEL,
        )
        parts.append(s3d.at(butt, z=0.0))

        # Octagonal ribbed grip
        z_grip_bot = 8.0
        grip = s3d.material(
            s3d.cone("grip_core", grip_r * 2.12, grip_len, d2=grip_r * 2.0),
            *GRIP,
        )
        parts.append(s3d.at(grip, z=z_grip_bot))

        for i in range(grip_ribs):
            t = i / (grip_ribs - 1)
            rz = z_grip_bot + grip_len * (0.14 + 0.72 * t)
            rib = s3d.material(s3d.cylinder(f"grip_wrap_{i}", grip_r * 2.22, 10.0), *WRAP)
            parts.append(s3d.at(rib, z=rz - 5.0))

        # Transition collar
        z_base = z_grip_bot + grip_len
        collar = s3d.material(
            s3d.cone("guard_tang_collar", grip_r * 2.24, 14.0, d2=grip_r * 2.08),
            *DARK_STEEL,
        )
        parts.append(s3d.at(collar, z=z_base - 4.0))

    # Swept cranked octagonal tire iron shaft
    pts = [
        (0.0, 0.0, z_base),
        (0.0, 0.0, z_base + blade_len * 0.72),
        (0.0, 35.0, z_base + blade_len * 0.86),
        (0.0, 85.0, z_base + blade_len),
    ]
    path = s3d.spline(pts)
    body = s3d.material(
        s3d.sweep("tire_iron_body", s3d.polygon(8, grip_r * 1.44), path),
        *STEEL,
    )
    parts.append(body)

    # Hex lug nut socket head at +Y end
    with s3d.facets(6):
        socket = s3d.material(s3d.tube("tire_iron_lug_socket", 54.0, 32.0, 48.0), *DARK_STEEL)
        parts.append(
            s3d.at(
                socket,
                y=90.0,
                z=z_base + blade_len,
                rx=90.0,
            )
        )

    asm = s3d.assembly("melee_tire_iron", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
