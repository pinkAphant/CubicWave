"""Tactical Cyber-Katana (2H Mashup) — oval wrapped tsuka hilt, hexagonal tech-tsuba, copper habaki, and swept 780 mm mono-edge blade with neon edge spine, ~1100 mm tall, seated at z=0."""
import sand3d as s3d

STEEL = ("chrome", "#CFD8E0")
DARK_STEEL = ("steel", "#262D36")
COPPER = ("copper", "#D17B45")
WRAP = ("fabric", "#1A1E24")
ACCENT = ("light", "#00FFB2")


def _make_katana_ring(z, width, thickness, bevel, curve_y):
    hw = width * 0.5
    ht = thickness * 0.5
    bv = min(bevel, hw * 0.85)
    pts = [
        (0.0, hw + curve_y),
        (ht, hw - bv + curve_y),
        (ht, -hw + curve_y),
        (-ht, -hw + curve_y),
        (-ht, hw - bv + curve_y),
    ]
    return s3d.at(s3d.poly(pts), z=z)


def build():
    parts = []
    # Kashira end cap seated at z=0
    kashira = s3d.material(s3d.box("tsuka_kashira", 26.0, 38.0, 18.0), *DARK_STEEL)
    parts.append(s3d.at(kashira, z=0.0))

    # Oval two-handed tsuka grip (270 mm) with diamond ito-wrap ridges
    z_grip = 16.0
    grip_len = 270.0
    with s3d.facets(10):
        tsuka = s3d.material(
            s3d.loft(
                "tsuka_core",
                s3d.at(s3d.ellipse(24.0, 36.0), z=z_grip),
                s3d.at(s3d.ellipse(22.0, 34.0), z=z_grip + grip_len),
            ),
            *WRAP,
        )
        parts.append(tsuka)

    for i in range(11):
        rz = z_grip + 14.0 + i * 24.0
        wrap_band = s3d.material(s3d.box(f"tsuka_ito_band_{i:02d}", 27.0, 39.0, 10.0), *DARK_STEEL)
        parts.append(s3d.at(wrap_band, z=rz))

    # Hexagonal tactical tsuba guard
    z_tsuba = z_grip + grip_len
    with s3d.facets(6):
        tsuba = s3d.material(s3d.cylinder("tactical_tsuba", 92.0, 12.0), *DARK_STEEL)
        parts.append(s3d.at(tsuba, z=z_tsuba))
        tsuba_rim = s3d.material(s3d.cylinder("tsuba_accent_ring", 64.0, 14.0), *ACCENT, emission=3.5)
        parts.append(s3d.at(tsuba_rim, z=z_tsuba - 1.0))

    # Copper habaki blade collar
    z_habaki = z_tsuba + 12.0
    habaki = s3d.material(s3d.box("copper_habaki", 18.0, 42.0, 32.0), *COPPER)
    parts.append(s3d.at(habaki, z=z_habaki))

    # Swept 780 mm katana blade with subtle sori curve
    z_blade = z_habaki + 28.0
    blade_len = 780.0
    body_len = 670.0
    curve = 88.0
    segments = 10
    sections = []
    for i in range(segments + 1):
        t = i / segments
        w = 38.0 * (1.0 - 0.30 * t)
        th = 10.0 * (1.0 - 0.30 * t)
        cy = curve * t * t
        sections.append(_make_katana_ring(z_blade + t * body_len, w, th, 14.0, cy))
    # Kissaki swept point
    sections.append(_make_katana_ring(z_blade + blade_len, 3.0, 1.5, 1.0, curve * 1.18 + 14.0))

    blade = s3d.material(s3d.loft("katana_blade", *sections, tip="flat"), *STEEL)
    parts.append(blade)

    # Glowing thermal edge spine strip along rear mune curve
    spine_pts = []
    for i in range(9):
        t = i / 8.0
        w = 38.0 * (1.0 - 0.30 * t)
        cy = curve * t * t - w * 0.5 - 1.5
        spine_pts.append((0.0, cy, z_blade + t * body_len))
    thermal_spine = s3d.material(
        s3d.sweep("thermal_spine_conduit", s3d.rect(4.0, 5.0), s3d.spline(spine_pts)),
        *ACCENT,
        emission=4.0,
    )
    parts.append(thermal_spine)

    asm = s3d.assembly("melee_tactical_katana", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
