"""Compact Dagger (1H) — faceted ball-pommel fighting dagger ported from threejs-khr-melee, ~475 mm tall, seated at z=0."""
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
    # Parameters in mm (from MELEE_PRESETS['dagger'])
    pommel_size = 25.0
    grip_len = 125.0
    grip_r = 17.0
    grip_ribs = 6
    guard_w = 90.0
    guard_h = 18.0
    guard_d = 35.0
    blade_len = 290.0
    blade_w = 42.0
    blade_t = 12.0
    blade_bevel = 14.0
    blade_taper = 0.25
    tip_len = 85.0
    segments = 5

    # Faceted ball pommel seated at z=0
    ball_r = pommel_size * 0.8
    with s3d.facets(8):
        pommel = s3d.material(s3d.sphere("pommel_ball", ball_r * 2.0), *DARK_STEEL)
        parts.append(s3d.at(pommel, z=ball_r))

    collar_h = max(8.0, pommel_size * 0.28)
    z_collar = ball_r * 1.72
    with s3d.facets(12):
        p_collar = s3d.material(
            s3d.cone("pommel_tang_collar", max(grip_r * 2.08, pommel_size * 1.04), collar_h, d2=grip_r * 2.18),
            *DARK_STEEL,
        )
        parts.append(s3d.at(p_collar, z=z_collar))

        # Compact ribbed leather grip
        z_grip_bot = z_collar + collar_h - 2.0
        grip_core = s3d.material(
            s3d.cone("grip_core", grip_r * 2.12, grip_len, d2=grip_r * 2.0),
            *GRIP,
        )
        parts.append(s3d.at(grip_core, z=z_grip_bot))

        for i in range(grip_ribs):
            t = i / (grip_ribs - 1)
            rz = z_grip_bot + grip_len * (0.09 + 0.82 * t)
            rib = s3d.material(s3d.cylinder(f"grip_wrap_{i}", grip_r * 2.22, 8.0), *WRAP)
            parts.append(s3d.at(rib, z=rz - 4.0))

        z_guard = z_grip_bot + grip_len
        g_collar = s3d.material(
            s3d.cone("guard_tang_collar", grip_r * 2.32, 8.0, d2=grip_r * 2.2),
            *DARK_STEEL,
        )
        parts.append(s3d.at(g_collar, z=z_guard - 2.0))

    # Slab guard
    guard_bar = s3d.material(s3d.box("guard_slab", guard_d, guard_w, guard_h), *DARK_STEEL)
    parts.append(s3d.at(guard_bar, z=z_guard))

    # Blade tang bolster
    z_blade = z_guard + guard_h
    bolster = s3d.material(
        s3d.box("blade_tang_collar", blade_t * 1.38, blade_w * 1.06, 14.0),
        *DARK_STEEL,
    )
    parts.append(s3d.at(bolster, z=z_blade - 2.0))

    # Sharp-tapered double-edged dagger blade
    body_len = blade_len - tip_len
    sections = []
    for i in range(segments + 1):
        t = i / segments
        w = max(5.0, blade_w * (1.0 - (1.0 - blade_taper) * t))
        th = max(2.0, blade_t * (1.0 - 0.35 * t))
        sections.append(_make_blade_ring(z_blade + t * body_len, w, th, blade_bevel))
    sections.append(_make_blade_ring(z_blade + blade_len, 2.0, 1.2, 0.8))

    blade = s3d.material(s3d.loft("blade_main", *sections, tip="flat"), *STEEL)
    parts.append(blade)

    asm = s3d.assembly("melee_dagger", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
