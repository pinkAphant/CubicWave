"""Chain-Greatsword (2H Mashup) — heavy two-handed broadsword fused with an armored industrial chainsaw motor and 24-tooth cutting track, ~1480 mm tall, seated at z=0."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C2CC")
DARK_STEEL = ("steel", "#353E49")
HAZARD = ("painted_metal", "#E09B1F")
GRIP = ("leather", "#402A1E")
WRAP = ("rubber", "#1B1E23")
BRASS = ("brass", "#C9963A")


def build():
    parts = []
    # Heavy ring pommel seated at z=0
    with s3d.facets(12):
        pommel = s3d.material(s3d.torus("pommel_ring", 54.0, 18.0), *DARK_STEEL)
        parts.append(s3d.at(pommel, z=36.0, ry=90.0))

        collar = s3d.material(s3d.cone("pommel_collar", 48.0, 16.0, d2=52.0), *DARK_STEEL)
        parts.append(s3d.at(collar, z=66.0))

        # Two-handed 9-ribbed grip (300 mm)
        z_grip = 80.0
        grip = s3d.material(s3d.cone("grip_core", 48.0, 300.0, d2=44.0), *GRIP)
        parts.append(s3d.at(grip, z=z_grip))
        for i in range(9):
            rz = z_grip + 24.0 + i * 31.5
            rib = s3d.material(s3d.cylinder(f"grip_wrap_{i}", 51.0, 10.0), *WRAP)
            parts.append(s3d.at(rib, z=rz))

    # Wide industrial crossguard with angled exhaust ports
    z_guard = 380.0
    guard = s3d.material(s3d.box("guard_cross", 56.0, 230.0, 26.0), *DARK_STEEL)
    parts.append(s3d.at(guard, z=z_guard))
    for idx, sign in enumerate((-1, 1)):
        quillon = s3d.material(s3d.box(f"guard_quillon_{idx}", 44.0, 72.0, 22.0), *HAZARD)
        parts.append(s3d.at(quillon, y=sign * 105.0, z=z_guard + 12.0, rx=sign * 26.0))

    # Motor cowling housing at blade root
    z_motor = z_guard + 24.0
    motor = s3d.material(s3d.box("chain_motor_housing", 74.0, 136.0, 160.0), *HAZARD)
    parts.append(s3d.at(motor, y=-10.0, z=z_motor))

    # Twin brass exhaust stacks on rear spine
    with s3d.facets(8):
        for idx, sx in enumerate((-26.0, 26.0)):
            pipe = s3d.material(s3d.cylinder(f"exhaust_pipe_{idx}", 18.0, 68.0), *BRASS)
            parts.append(s3d.at(pipe, x=sx, y=-82.0, z=z_motor + 50.0, rx=-32.0))

    # Armored greatsword blade shroud (960 mm)
    z_blade = z_motor + 110.0
    blade_len = 960.0
    spine_casing = s3d.material(s3d.box("blade_armor_spine", 36.0, 74.0, blade_len - 90.0), *DARK_STEEL)
    parts.append(s3d.at(spine_casing, y=-18.0, z=z_blade))

    # Guide rail core
    rail = s3d.material(s3d.box("chain_guide_rail", 22.0, 108.0, blade_len), *STEEL)
    parts.append(s3d.at(rail, y=6.0, z=z_blade))

    # Slanted nose tip armor plate
    nose = s3d.material(s3d.wedge("blade_nose_cap", 34.0, 96.0, 110.0, top=0.15), *HAZARD)
    parts.append(s3d.at(nose, y=2.0, z=z_blade + blade_len - 10.0))

    # 24 heavy serrated chain teeth along +Y cutting edge
    with s3d.facets(4):
        for i in range(24):
            tz = z_blade + 24.0 + i * ((blade_len - 48.0) / 23.0)
            tooth = s3d.material(s3d.cone(f"chain_tooth_{i:02d}", 24.0, 32.0, d2=2.0), *STEEL)
            parts.append(s3d.at(tooth, y=58.0, z=tz, rx=-78.0))

    asm = s3d.assembly("melee_chainsaw_greatsword", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
