"""Wrecking Crowbar (1H) — forged octagonal red-oxide steel pry bar with gooseneck beak ported from threejs-khr-melee, ~810 mm tall, seated at z=0."""
import sand3d as s3d

RED_STEEL = ("painted_metal", "#A54F3F")
DARK_STEEL = ("steel", "#3F4B59")
GRIP = ("rubber", "#2B2D30")


def build():
    parts = []
    # Parameters in mm (from MELEE_PRESETS['crowbar'])
    pommel_size = 28.0
    grip_len = 250.0
    grip_r = 16.0
    blade_len = 460.0

    # Hooked flat chisel pry-pommel at z=0
    hook_block = s3d.material(
        s3d.box("pommel_pry_hook", grip_r * 1.45, pommel_size * 1.2, pommel_size),
        *DARK_STEEL,
    )
    parts.append(s3d.at(hook_block, z=0.0))

    with s3d.facets(8):
        collar_h = max(8.0, pommel_size * 0.30)
        p_collar = s3d.material(
            s3d.cone("pommel_tang_collar", max(grip_r * 2.08, pommel_size * 1.04), collar_h, d2=grip_r * 2.18),
            *DARK_STEEL,
        )
        parts.append(s3d.at(p_collar, z=pommel_size - 2.0))

        # Octagonal grip shaft
        z_grip_bot = pommel_size + collar_h - 4.0
        grip = s3d.material(
            s3d.cone("grip_core", grip_r * 2.12, grip_len, d2=grip_r * 2.0),
            *GRIP,
        )
        parts.append(s3d.at(grip, z=z_grip_bot))

        # Collar transitioning to forged bar
        z_base = z_grip_bot + grip_len
        t_collar = s3d.material(
            s3d.cone("guard_tang_collar", grip_r * 2.24, 14.0, d2=grip_r * 2.08),
            *DARK_STEEL,
        )
        parts.append(s3d.at(t_collar, z=z_base - 4.0))

    # Swept octagonal red-oxide crowbar shaft + curved gooseneck pry beak
    pts = [(0.0, 0.0, z_base)]
    for i in range(1, 7):
        pts.append((0.0, 0.0, z_base + (blade_len * i) / 6.0))
    pts.append((0.0, 25.0, z_base + blade_len + 35.0))
    pts.append((0.0, 75.0, z_base + blade_len + 55.0))
    pts.append((0.0, 108.0, z_base + blade_len + 38.0))

    path = s3d.spline(pts)
    bar = s3d.material(
        s3d.sweep("crowbar_body", s3d.polygon(8, grip_r * 1.6), path),
        *RED_STEEL,
    )
    parts.append(bar)

    # Twin split nail-puller claw tips at gooseneck end
    for idx, sx in enumerate((-9.0, 9.0)):
        claw = s3d.material(s3d.box(f"crowbar_claw_{idx}", 7.0, 26.0, 10.0), *DARK_STEEL)
        parts.append(
            s3d.at(
                claw,
                x=sx,
                y=114.0,
                z=z_base + blade_len + 32.0,
                rx=-28.0,
            )
        )

    asm = s3d.assembly("melee_crowbar", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
