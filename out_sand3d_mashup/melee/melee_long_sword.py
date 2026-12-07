"""Long Sword (1H) — hand-and-a-half broadsword with ring pommel ported from threejs-khr-melee, ~1240 mm tall, seated at z=0."""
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
    # Parameters in mm (from MELEE_PRESETS['long_sword'])
    pommel_size = 30.0
    grip_len = 220.0
    grip_r = 20.0
    grip_ribs = 6
    guard_w = 140.0
    guard_h = 18.0
    guard_d = 35.0
    blade_len = 940.0
    blade_w = 72.0
    blade_t = 16.0
    blade_bevel = 14.0
    blade_taper = 0.42
    tip_len = 110.0
    segments = 8

    # Ring pommel seated at z=0
    major_r = pommel_size * 0.68
    tube_r = pommel_size * 0.23
    ring_outer_r = major_r + tube_r
    with s3d.facets(12):
        ring_pommel = s3d.material(
            s3d.torus("pommel_ring", major_r * 2.0, tube_r * 2.0),
            *DARK_STEEL,
        )
        parts.append(s3d.at(ring_pommel, z=ring_outer_r, ry=90.0))

        collar_h = max(8.0, pommel_size * 0.28)
        z_collar = ring_outer_r * 1.82
        p_collar = s3d.material(
            s3d.cone("pommel_tang_collar", max(grip_r * 2.08, pommel_size * 1.04), collar_h, d2=grip_r * 2.18),
            *DARK_STEEL,
        )
        parts.append(s3d.at(p_collar, z=z_collar))

        # Ribbed leather grip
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
            s3d.cone("guard_tang_collar", grip_r * 2.32, 10.0, d2=grip_r * 2.2),
            *DARK_STEEL,
        )
        parts.append(s3d.at(g_collar, z=z_guard - 2.0))

    # Crossguard + swept quillons
    guard_bar = s3d.material(s3d.box("guard_cross", guard_d, guard_w, guard_h), *DARK_STEEL)
    parts.append(s3d.at(guard_bar, z=z_guard))

    for idx, sign in enumerate((-1, 1)):
        quillon = s3d.material(
            s3d.box(f"guard_quillon_{idx}", guard_d * 0.78, guard_w * 0.28, guard_h * 0.8),
            *DARK_STEEL,
        )
        parts.append(
            s3d.at(
                quillon,
                y=sign * guard_w * 0.45,
                z=z_guard + guard_h * 0.45,
                rx=sign * 24.0,
            )
        )

    # Blade tang bolster
    z_blade = z_guard + guard_h
    bolster = s3d.material(
        s3d.box("blade_tang_collar", blade_t * 1.38, blade_w * 1.06, 16.0),
        *DARK_STEEL,
    )
    parts.append(s3d.at(bolster, z=z_blade - 2.0))

    # Lofted 8-segment double-edged longsword blade
    body_len = blade_len - tip_len
    sections = []
    for i in range(segments + 1):
        t = i / segments
        w = max(6.0, blade_w * (1.0 - (1.0 - blade_taper) * t))
        th = max(2.0, blade_t * (1.0 - 0.35 * t))
        sections.append(_make_blade_ring(z_blade + t * body_len, w, th, blade_bevel))
    sections.append(_make_blade_ring(z_blade + blade_len, 2.5, 1.5, 1.0))

    blade = s3d.material(s3d.loft("blade_main", *sections, tip="flat"), *STEEL)
    parts.append(blade)

    # Twin recessed fuller strips along central blade spine
    for idx, sign in enumerate((-1, 1)):
        fuller = s3d.material(
            s3d.box(f"blade_fuller_ridge_{idx}", 2.5, 10.0, body_len * 0.65),
            *DARK_STEEL,
        )
        parts.append(s3d.at(fuller, x=sign * (blade_t * 0.44), z=z_blade + 20.0))

    asm = s3d.assembly("melee_long_sword", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
