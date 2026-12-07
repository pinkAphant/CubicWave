"""Rail Warhammer (2H Mashup) — electromagnetic siege warhammer with twin copper rail-coils, beveled impact head, and rear piercing spike, ~1360 mm tall, seated at z=0."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C2CC")
DARK_STEEL = ("steel", "#36404D")
COPPER = ("copper", "#C97542")
GRIP = ("rubber", "#24272B")
COIL_GLOW = ("light", "#FF9A2E")


def build():
    parts = []
    # Heavy hexagonal pommel cap seated at z=0
    with s3d.facets(6):
        pommel = s3d.material(s3d.cone("pommel_hex_cap", 44.0, 28.0, d2=56.0), *DARK_STEEL)
        parts.append(s3d.at(pommel, z=0.0))

    # Reinforced octagonal steel haft (1060 mm) with twin rubber grip zones
    with s3d.facets(8):
        shaft = s3d.material(s3d.cylinder("warhammer_shaft", 36.0, 1080.0), *DARK_STEEL)
        parts.append(s3d.at(shaft, z=26.0))

        for z_idx, z_start in enumerate((65.0, 560.0)):
            for i in range(7):
                rib = s3d.material(s3d.cylinder(f"grip_band_{z_idx}_{i}", 42.0, 14.0), *GRIP)
                parts.append(s3d.at(rib, z=z_start + i * 32.0))

        # Flared collar + capacitor block
        z_head = 1090.0
        neck = s3d.material(s3d.cone("head_neck_collar", 44.0, 40.0, d2=68.0), *DARK_STEEL)
        parts.append(s3d.at(neck, z=z_head - 32.0))

    # Central hammer head core block
    head_core = s3d.material(s3d.box("hammer_core_block", 104.0, 150.0, 130.0), *DARK_STEEL)
    parts.append(s3d.at(head_core, z=z_head))

    # Forward stepped kinetic impact anvil (+Y)
    anvil_base = s3d.material(s3d.box("impact_anvil_base", 118.0, 48.0, 146.0), *STEEL)
    parts.append(s3d.at(anvil_base, y=96.0, z=z_head - 8.0))
    anvil_face = s3d.material(s3d.box("impact_anvil_face", 106.0, 26.0, 132.0), *STEEL)
    parts.append(s3d.at(anvil_face, y=130.0, z=z_head - 1.0))

    # Twin electromagnetic rail-bars & copper capacitor coils flanking the hammer head
    for idx, sx in enumerate((-62.0, 62.0)):
        rail = s3d.material(s3d.box(f"em_rail_bar_{idx}", 14.0, 180.0, 22.0), *STEEL)
        parts.append(s3d.at(rail, x=sx, y=24.0, z=z_head + 54.0))
        for ci, cy in enumerate((-30.0, 20.0, 70.0)):
            coil = s3d.material(s3d.box(f"copper_coil_{idx}_{ci}", 18.0, 22.0, 48.0), *COPPER)
            parts.append(s3d.at(coil, x=sx, y=cy, z=z_head + 41.0))

    # Glowing amber energy conduit core along top spine
    conduit = s3d.material(
        s3d.box("rail_energy_core", 32.0, 160.0, 18.0),
        *COIL_GLOW,
        emission=4.5,
    )
    parts.append(s3d.at(conduit, y=18.0, z=z_head + 126.0))

    # Rear armor-piercing war-pick spike (-Y)
    with s3d.facets(4):
        rear_spike = s3d.material(s3d.cone("rear_piercing_spike", 54.0, 145.0, d2=3.0), *STEEL)
        parts.append(s3d.at(rear_spike, y=-72.0, z=z_head + 65.0, rx=90.0))

        # Top crown finial spike (+Z)
        top_spike = s3d.material(s3d.cone("crown_finial_spike", 42.0, 110.0, d2=3.0), *STEEL)
        parts.append(s3d.at(top_spike, z=z_head + 140.0))

    asm = s3d.assembly("melee_rail_warhammer", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
