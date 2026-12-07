"""Salvage Hatchet (1H) — forged camp hatchet with beveled wedge axe head and ribbed haft ported from threejs-khr-melee, ~680 mm tall, seated at z=0."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C2CC")
DARK_STEEL = ("steel", "#3F4B59")
GRIP = ("leather", "#503527")
WRAP = ("leather", "#2F2019")
WOOD = ("oak", "#7A5230")


def build():
    parts = []
    # Parameters in mm (from MELEE_PRESETS['hatchet'])
    pommel_size = 30.0
    grip_len = 240.0
    grip_r = 19.0
    grip_ribs = 4
    shaft_len = 250.0
    blade_h = 160.0
    blade_w = 140.0
    blade_t = 26.0

    # Disk pommel seated at z=0
    disk_h = pommel_size * 0.6
    collar_h = max(8.0, pommel_size * 0.28)
    with s3d.facets(10):
        pommel = s3d.material(
            s3d.cone("pommel_disk", pommel_size * 1.7, disk_h, d2=pommel_size * 2.0),
            *DARK_STEEL,
        )
        parts.append(s3d.at(pommel, z=0.0))

    with s3d.facets(12):
        p_collar = s3d.material(
            s3d.cone("pommel_tang_collar", max(grip_r * 2.08, pommel_size * 1.04), collar_h, d2=grip_r * 2.18),
            *DARK_STEEL,
        )
        parts.append(s3d.at(p_collar, z=disk_h - 2.0))

        # Ribbed lower grip
        z_grip_bot = disk_h + collar_h - 2.0
        grip = s3d.material(
            s3d.cone("grip_core", grip_r * 2.12, grip_len, d2=grip_r * 2.0),
            *GRIP,
        )
        parts.append(s3d.at(grip, z=z_grip_bot))

        for i in range(grip_ribs):
            t = i / (grip_ribs - 1)
            rz = z_grip_bot + grip_len * (0.09 + 0.82 * t)
            rib = s3d.material(s3d.cylinder(f"grip_wrap_{i}", grip_r * 2.22, 9.0), *WRAP)
            parts.append(s3d.at(rib, z=rz - 4.5))

        # Transition collar + oak haft
        z_shaft = z_grip_bot + grip_len
        t_collar = s3d.material(
            s3d.cone("guard_tang_collar", grip_r * 2.24, 14.0, d2=grip_r * 2.08),
            *DARK_STEEL,
        )
        parts.append(s3d.at(t_collar, z=z_shaft - 4.0))

        shaft = s3d.material(
            s3d.cone("shaft_main", grip_r * 1.80, shaft_len + 24.0, d2=grip_r * 1.68),
            *WOOD,
        )
        parts.append(s3d.at(shaft, z=z_shaft + 6.0))

    # Forged axe eye collar
    z_head = z_shaft + 8.0 + shaft_len
    with s3d.facets(8):
        eye = s3d.material(
            s3d.cone("hatchet_tang_collar", grip_r * 1.84, 28.0, d2=grip_r * 1.96),
            *DARK_STEEL,
        )
        parts.append(s3d.at(eye, z=z_head - 20.0))

    # Sweeping bearded hatchet head: lofted in X from poll to sharp cutting bit along +Y
    # Profile in YZ plane, extruded along X then tapered at cutting edge
    poll = s3d.material(
        s3d.box("hatchet_poll_block", blade_t * 1.15, blade_w * 0.34, blade_h * 0.72),
        *DARK_STEEL,
    )
    parts.append(s3d.at(poll, y=-blade_w * 0.14, z=z_head - 12.0))

    # Lofted wedge blade from eye (y=0) to sharp cutting edge (y=+blade_w*0.92)
    s_root = s3d.at(
        s3d.poly([
            (-blade_t * 0.5, 0.0),
            (blade_t * 0.5, 0.0),
            (blade_t * 0.5, blade_h * 0.75),
            (-blade_t * 0.5, blade_h * 0.75),
        ]),
        rx=90.0,
        y=0.0,
        z=z_head - 12.0,
    )
    s_mid = s3d.at(
        s3d.poly([
            (-blade_t * 0.32, -blade_h * 0.14),
            (blade_t * 0.32, -blade_h * 0.14),
            (blade_t * 0.32, blade_h * 0.86),
            (-blade_t * 0.32, blade_h * 0.86),
        ]),
        rx=90.0,
        y=blade_w * 0.52,
        z=z_head - 12.0,
    )
    s_edge = s3d.at(
        s3d.poly([
            (-1.5, -blade_h * 0.25),
            (1.5, -blade_h * 0.25),
            (1.5, blade_h * 0.95),
            (-1.5, blade_h * 0.95),
        ]),
        rx=90.0,
        y=blade_w * 0.92,
        z=z_head - 12.0,
    )
    head_blade = s3d.material(s3d.loft("blade_main", s_root, s_mid, s_edge, tip="flat"), *STEEL)
    parts.append(head_blade)

    asm = s3d.assembly("melee_hatchet", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
