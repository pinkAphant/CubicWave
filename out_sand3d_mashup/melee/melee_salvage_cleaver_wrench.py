"""Salvage Cleaver-Wrench (1H Mashup) — post-apocalyptic pipe-wrench shaft with hex knurl nut and bolted heavy perforated cleaver blade, ~760 mm tall, seated at z=0."""
import sand3d as s3d

RED_IRON = ("painted_metal", "#A63D2F")
STEEL = ("brushed_steel", "#BAC3CC")
DARK_STEEL = ("steel", "#3B424B")
GRIP = ("rubber", "#222428")
BRASS = ("brass", "#C9983E")


def build():
    parts = []
    # Flared pipe-wrench lanyard loop butt seated at z=0
    with s3d.facets(10):
        lanyard = s3d.material(s3d.torus("wrench_lanyard_ring", 42.0, 14.0), *RED_IRON)
        parts.append(s3d.at(lanyard, z=28.0, ry=90.0))

        # Rubber-taped pipe handle (240 mm)
        z_grip = 50.0
        handle = s3d.material(s3d.cylinder("wrench_pipe_handle", 38.0, 250.0), *GRIP)
        parts.append(s3d.at(handle, z=z_grip))
        for i in range(6):
            tape = s3d.material(s3d.cylinder(f"handle_tape_rib_{i}", 42.0, 10.0), *DARK_STEEL)
            parts.append(s3d.at(tape, z=z_grip + 22.0 + i * 38.0))

    # Cast red-iron wrench body + knurled brass adjustment wheel
    z_jaw = z_grip + 246.0
    wrench_body = s3d.material(s3d.box("wrench_cast_housing", 42.0, 68.0, 110.0), *RED_IRON)
    parts.append(s3d.at(wrench_body, z=z_jaw))

    with s3d.facets(12):
        adj_nut = s3d.material(s3d.cylinder("wrench_knurl_wheel", 54.0, 28.0), *BRASS)
        parts.append(s3d.at(adj_nut, y=14.0, z=z_jaw + 38.0))

    # Fixed upper wrench hook jaw clamping the cleaver spine
    hook_jaw = s3d.material(s3d.box("wrench_hook_jaw", 34.0, 96.0, 64.0), *DARK_STEEL)
    parts.append(s3d.at(hook_jaw, y=14.0, z=z_jaw + 102.0))

    # Heavy salvaged butcher cleaver blade (360 mm tall, 140 mm wide) bolted to the jaw
    z_blade = z_jaw + 110.0
    blade_h = 350.0
    # Lofted cleaver wedge from thick spine (-Y) to razor edge (+Y)
    s_spine = s3d.at(
        s3d.poly([(-10.0, 0.0), (10.0, 0.0), (10.0, blade_h), (-10.0, blade_h)]),
        rx=90.0,
        y=-20.0,
        z=z_blade,
    )
    s_mid = s3d.at(
        s3d.poly([(-7.0, -10.0), (7.0, -10.0), (7.0, blade_h + 10.0), (-7.0, blade_h + 10.0)]),
        rx=90.0,
        y=55.0,
        z=z_blade,
    )
    s_edge = s3d.at(
        s3d.poly([(-1.2, -16.0), (1.2, -16.0), (1.2, blade_h - 14.0), (-1.2, blade_h - 14.0)]),
        rx=90.0,
        y=124.0,
        z=z_blade,
    )
    cleaver = s3d.material(s3d.loft("salvage_cleaver_blade", s_spine, s_mid, s_edge, tip="flat"), *STEEL)
    parts.append(cleaver)

    # Reinforced bolted spine clamp plate + 4 hex bolts
    clamp = s3d.material(s3d.box("cleaver_spine_clamp", 28.0, 32.0, 260.0), *DARK_STEEL)
    parts.append(s3d.at(clamp, y=-18.0, z=z_blade + 42.0))

    with s3d.facets(6):
        for i in range(4):
            bolt = s3d.material(s3d.cylinder(f"clamp_hex_bolt_{i}", 16.0, 38.0), *BRASS)
            parts.append(s3d.at(bolt, x=-19.0, y=-16.0, z=z_blade + 74.0 + i * 64.0, ry=90.0))

        # Iconic cleaver hanging hole boss ring near upper tip
        hole_ring = s3d.material(s3d.tube("cleaver_hang_ring", 32.0, 18.0, 18.0), *DARK_STEEL)
        parts.append(s3d.at(hole_ring, x=-9.0, y=68.0, z=z_blade + blade_h - 46.0, ry=90.0))

    asm = s3d.assembly("melee_salvage_cleaver_wrench", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
