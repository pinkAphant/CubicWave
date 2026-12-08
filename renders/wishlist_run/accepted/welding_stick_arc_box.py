"""Classic heavy-iron Lincoln-style stick arc-welder transformer box seated at z=0."""
import sand3d as s3d

RED = ("painted_metal", "#B32B24")
BLACK = ("rubber", "#222426")
STEEL = ("brushed_steel", "#A4ACB4")


def build():
    parts = []
    # Tombstone-curved red steel housing (440 x 560 x 520)
    parts.append(s3d.at(s3d.material(s3d.box("welder_body", 440, 560, 520), *RED), z=0))
    # Top amperage crank wheel
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("amp_crank", 110, 44), *BLACK), x=120, y=-120, z=520))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crank_nut", 36, 24), *STEEL), x=120, y=-120, z=564))
    # Slotted vents on front face
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"vent_{i}", 280, 16, 24), *BLACK), x=0, y=-284, z=120 + i * 64))
    # Heavy rubber stinger leads
    parts.append(s3d.at(s3d.material(s3d.box("stinger_lead", 24, 24, 320), *BLACK), x=-240, y=-180, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("clamp_lead", 24, 24, 320), *BLACK), x=-240, y=180, z=180))
    asm = s3d.assembly("welding_stick_arc_box", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
