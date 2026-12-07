"""Plasma Halberd (2H Mashup) — long tactical polearm fusing a spear shaft with a glowing cyan crescent energy axe blade and plasma pike tip, ~1820 mm tall, seated at z=0."""
import sand3d as s3d

DARK_STEEL = ("steel", "#2F3844")
CHROME = ("chrome", "#C6D0D8")
WRAP = ("rubber", "#181B20")
COPPER = ("copper", "#C87643")
PLASMA_CORE = ("light", "#F0FCFF")
PLASMA_EDGE = ("glass", "#3CE2FF")


def build():
    parts = []
    # Counterweight spike butt cap seated at z=0
    with s3d.facets(8):
        butt_spike = s3d.material(s3d.cone("butt_counterweight", 8.0, 56.0, d2=36.0), *CHROME)
        parts.append(s3d.at(butt_spike, z=0.0))

    # Lower ribbed shaft grip + upper polearm shaft (total ~1320 mm)
    with s3d.facets(12):
        shaft = s3d.material(s3d.cylinder("halberd_shaft", 32.0, 1300.0), *DARK_STEEL)
        parts.append(s3d.at(shaft, z=54.0))

        # Two hand-grip wrapped zones
        for zone_idx, z_start in enumerate((140.0, 740.0)):
            for i in range(6):
                rib = s3d.material(s3d.cylinder(f"grip_wrap_{zone_idx}_{i}", 37.0, 12.0), *WRAP)
                parts.append(s3d.at(rib, z=z_start + i * 32.0))

        # Copper induction heat-sink rings below emitter head
        z_neck = 1320.0
        for i in range(4):
            fin = s3d.material(s3d.cylinder(f"heatsink_fin_{i}", 54.0 + i * 4.0, 10.0), *COPPER)
            parts.append(s3d.at(fin, z=z_neck + i * 20.0))

        # Main emitter housing block
        z_head = z_neck + 76.0
        emitter_body = s3d.material(s3d.box("emitter_housing", 42.0, 84.0, 140.0), *DARK_STEEL)
        parts.append(s3d.at(emitter_body, z=z_head))

        # Rear armor-piercing fluke beak (-Y)
        fluke = s3d.material(s3d.cone("rear_fluke_beak", 34.0, 115.0, d2=3.0), *CHROME)
        parts.append(s3d.at(fluke, y=-38.0, z=z_head + 78.0, rx=104.0))

        # Forward plasma projector arms (+Y)
        for idx, az in enumerate((z_head + 22.0, z_head + 116.0)):
            arm = s3d.material(s3d.box(f"projector_arm_{idx}", 28.0, 68.0, 18.0), *CHROME)
            parts.append(s3d.at(arm, y=64.0, z=az))

    # Sweeping translucent plasma crescent axe blade (+Y)
    blade_prof = s3d.poly([
        (38.0, -35.0),
        (165.0, -110.0),
        (210.0, 0.0),
        (195.0, 120.0),
        (140.0, 210.0),
        (38.0, 145.0),
    ])
    plasma_axe = s3d.material(
        s3d.extrude("plasma_crescent_blade", blade_prof, 10.0),
        *PLASMA_EDGE,
        opacity=0.45,
        emission=3.5,
    )
    parts.append(s3d.at(plasma_axe, x=-5.0, z=z_head + 16.0, rx=90.0, rz=90.0))

    # Bright white core plasma edge strip
    core_prof = s3d.poly([
        (135.0, -90.0),
        (170.0, -112.0),
        (215.0, 0.0),
        (198.0, 122.0),
        (142.0, 214.0),
        (120.0, 180.0),
        (172.0, 95.0),
        (182.0, 0.0),
    ])
    plasma_core = s3d.material(
        s3d.extrude("plasma_crescent_core", core_prof, 4.0),
        *PLASMA_CORE,
        emission=6.0,
    )
    parts.append(s3d.at(plasma_core, x=-2.0, z=z_head + 16.0, rx=90.0, rz=90.0))

    # Top glowing plasma pike spearhead (+Z)
    z_pike = z_head + 140.0
    with s3d.facets(4):
        pike_base = s3d.material(s3d.cone("pike_emitter_collar", 44.0, 28.0, d2=26.0), *CHROME)
        parts.append(s3d.at(pike_base, z=z_pike))
        pike_blade = s3d.material(
            s3d.cone("plasma_pike_tip", 28.0, 260.0, d2=2.0),
            *PLASMA_CORE,
            emission=5.5,
        )
        parts.append(s3d.at(pike_blade, z=z_pike + 24.0))

    asm = s3d.assembly("melee_plasma_halberd", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
