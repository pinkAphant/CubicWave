"""Heavy 5-channel modular rubber cable ramp with hinged high-vis lid and dog-bones."""
import sand3d as s3d

RUBBER = ("rubber", "#1E2022")
YELLOW = ("plastic", "#E8B820")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # 5-channel rubber cable ramp base (1000 x 620 x 95)
    parts.append(s3d.at(s3d.material(s3d.box("ramp_base", 1000, 620, 95), *RUBBER), z=0))
    # Hinged high-vis yellow lid strip along top
    parts.append(s3d.at(s3d.material(s3d.box("hinged_lid", 980, 120, 14), *YELLOW), y=220, z=81))
    # 4 steel dog-bone connectors linking ramp sections
    with s3d.facets(8):
        for i, cx in enumerate((-360, -120, 120, 360)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"dog_bone_{i}", 24, 140), *STEEL), x=cx, y=-240, z=81, rx=90))
    asm = s3d.assembly("ev_crowd_barricade_cable_protector_ramp", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
