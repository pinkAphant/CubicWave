"""Long Spear (2H) — polearm with ribbed grip, 1200 mm shaft, forged collar, and leaf spearhead ported from threejs-khr-melee, ~1760 mm tall, seated at z=0."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C2CC")
DARK_STEEL = ("steel", "#3F4B59")
GRIP = ("leather", "#503527")
WRAP = ("leather", "#2F2019")


def _make_spear_ring(z, width, thickness, bevel):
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
    # Parameters in mm (from MELEE_PRESETS['spear'])
    pommel_size = 18.0
    grip_len = 250.0
    grip_r = 16.0
    grip_ribs = 5
    shaft_len = 1200.0
    blade_len = 280.0
    blade_w = 85.0
    blade_t = 18.0
    blade_bevel = 14.0
    blade_taper = 0.30
    tip_len = 110.0
    segments = 4

    # Compact disk butt pommel seated at z=0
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

        # Ribbed leather grip
        z_grip_bot = disk_h + collar_h - 2.0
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

        # Flush tang transition collar
        z_shaft = z_grip_bot + grip_len
        t_collar = s3d.material(
            s3d.cone("guard_tang_collar", grip_r * 2.24, 14.0, d2=grip_r * 2.08),
            *DARK_STEEL,
        )
        parts.append(s3d.at(t_collar, z=z_shaft - 4.0))

        # Long tapered shaft (1200 mm)
        shaft = s3d.material(
            s3d.cone("shaft_main", grip_r * 1.80, shaft_len + 4.0, d2=grip_r * 1.64),
            *DARK_STEEL,
        )
        parts.append(s3d.at(shaft, z=z_shaft + 6.0))

    # Forged spearhead socket collar
    z_head = z_shaft + 8.0 + shaft_len
    with s3d.facets(8):
        spear_collar = s3d.material(
            s3d.cone("spear_tang_collar", grip_r * 1.76, 24.0, d2=grip_r * 1.92),
            *DARK_STEEL,
        )
        parts.append(s3d.at(spear_collar, z=z_head - 16.0))

    # Leaf-shaped double-edged spearhead
    body_len = blade_len - tip_len
    sections = []
    for i in range(segments + 1):
        t = i / segments
        w = max(8.0, blade_w * (1.0 - (1.0 - blade_taper) * t))
        th = max(2.5, blade_t * (1.0 - 0.35 * t))
        sections.append(_make_spear_ring(z_head + t * body_len, w, th, blade_bevel))
    sections.append(_make_spear_ring(z_head + blade_len, 2.5, 1.5, 1.0))

    head = s3d.material(s3d.loft("spear_head", *sections, tip="flat"), *STEEL)
    parts.append(head)

    asm = s3d.assembly("melee_spear", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
