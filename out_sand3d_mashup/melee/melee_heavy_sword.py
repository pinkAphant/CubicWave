"""Heavy Two-Hander (2H) — broad greatsword with wide crossguard and ring pommel ported from threejs-khr-melee, ~1660 mm tall, seated at z=0."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C2CC")
DARK_STEEL = ("steel", "#3F4B59")
GRIP = ("leather", "#503527")
WRAP = ("leather", "#2F2019")


def _make_blade_ring(z, width, thickness, bevel):
    hw = width * 0.5
    ht = thickness * 0.5
    bv = min(bevel, hw * 0.85)
    pts = [
        (0.0, hw),
        (ht, hw - bv),
        (ht, -hw + bv),
        (0.0, -hw),
        (-ht, -hw + bv),
        (-ht, hw - bv),
    ]
    return s3d.at(s3d.poly(pts), z=z)


def build():
    parts = []
    # Parameters in mm (from MELEE_PRESETS['heavy_sword'])
    pommel_size = 38.0
    grip_len = 320.0
    grip_r = 23.0
    grip_ribs = 9
    guard_w = 200.0
    guard_h = 18.0
    guard_d = 35.0
    blade_len = 1240.0
    blade_w = 115.0
    blade_t = 24.0
    blade_bevel = 25.0
    blade_taper = 0.72
    tip_len = 110.0
    segments = 8

    # Heavy ring pommel seated at z=0
    major_r = pommel_size * 0.68
    tube_r = pommel_size * 0.23
    ring_outer_r = major_r + tube_r
    with s3d.facets(12):
        ring_pommel = s3d.material(
            s3d.torus("pommel_ring", major_r * 2.0, tube_r * 2.0),
            *DARK_STEEL,
        )
        parts.append(s3d.at(ring_pommel, z=ring_outer_r, ry=90.0))

        collar_h = max(10.0, pommel_size * 0.28)
        z_collar = ring_outer_r * 1.82
        p_collar = s3d.material(
            s3d.cone("pommel_tang_collar", max(grip_r * 2.08, pommel_size * 1.04), collar_h, d2=grip_r * 2.18),
            *DARK_STEEL,
        )
        parts.append(s3d.at(p_collar, z=z_collar))

        # Two-handed 9-ribbed grip
        z_grip_bot = z_collar + collar_h - 2.0
        grip_core = s3d.material(
            s3d.cone("grip_core", grip_r * 2.12, grip_len, d2=grip_r * 2.0),
            *GRIP,
        )
        parts.append(s3d.at(grip_core, z=z_grip_bot))

        for i in range(grip_ribs):
            t = i / (grip_ribs - 1)
            rz = z_grip_bot + grip_len * (0.09 + 0.82 * t)
            rib = s3d.material(s3d.cylinder(f"grip_wrap_{i}", grip_r * 2.22, 9.0), *WRAP)
            parts.append(s3d.at(rib, z=rz - 4.5))

        z_guard = z_grip_bot + grip_len
        g_collar = s3d.material(
            s3d.cone("guard_tang_collar", grip_r * 2.32, 12.0, d2=grip_r * 2.2),
            *DARK_STEEL,
        )
        parts.append(s3d.at(g_collar, z=z_guard - 2.0))

    # Wide greatsword crossguard + upturned quillons
    guard_bar = s3d.material(s3d.box("guard_cross", guard_d, guard_w, guard_h), *DARK_STEEL)
    parts.append(s3d.at(guard_bar, z=z_guard))

    for idx, sign in enumerate((-1, 1)):
        quillon = s3d.material(
            s3d.box(f"guard_quillon_{idx}", guard_d * 0.82, guard_w * 0.30, guard_h * 0.85),
            *DARK_STEEL,
        )
        parts.append(
            s3d.at(
                quillon,
                y=sign * guard_w * 0.46,
                z=z_guard + guard_h * 0.5,
                rx=sign * 24.0,
            )
        )

    # Heavy ricasso bolster collar
    z_blade = z_guard + guard_h
    bolster = s3d.material(
        s3d.box("blade_tang_collar", blade_t * 1.38, blade_w * 1.06, 22.0),
        *DARK_STEEL,
    )
    parts.append(s3d.at(bolster, z=z_blade - 2.0))

    # Massive double-edged greatsword blade
    body_len = blade_len - tip_len
    sections = []
    for i in range(segments + 1):
        t = i / segments
        w = max(8.0, blade_w * (1.0 - (1.0 - blade_taper) * t))
        th = max(3.0, blade_t * (1.0 - 0.35 * t))
        sections.append(_make_blade_ring(z_blade + t * body_len, w, th, blade_bevel))
    sections.append(_make_blade_ring(z_blade + blade_len, 4.0, 2.0, 1.5))

    blade = s3d.material(s3d.loft("blade_main", *sections, tip="flat"), *STEEL)
    parts.append(blade)

    # Reinforced central spine ribs
    for idx, sign in enumerate((-1, 1)):
        spine = s3d.material(
            s3d.box(f"blade_spine_rib_{idx}", 3.0, 14.0, body_len * 0.7),
            *DARK_STEEL,
        )
        parts.append(s3d.at(spine, x=sign * (blade_t * 0.42), z=z_blade + 24.0))

    asm = s3d.assembly("melee_heavy_sword", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
