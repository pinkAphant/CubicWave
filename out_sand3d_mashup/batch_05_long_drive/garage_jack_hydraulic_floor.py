"""Classic red 3-ton hydraulic floor trolley jack with 4 steel wheels and pump handle (1120x350x1040 mm)."""
import sand3d as s3d

JACK_RED = ("painted_metal", "#B32B24")
STEEL = ("steel", "#484C52")
RUBBER = ("rubber", "#222426")


def build():
    parts = []
    # 2 wide front steel rollers + 2 rear swivel casters
    with s3d.facets(16):
        for sx in (-155, 155):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fw_{sx}", 82, 42), *STEEL), x=sx, y=-240, z=41, ry=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rw_{sx}", 64, 30), *STEEL), x=sx, y=245, z=32, ry=90))
    # Flared side chassis plates
    for sx in (-125, 125):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_{sx}", 24, 580, 125), *JACK_RED), x=sx, z=32))
    # Central hydraulic ram + lift arm + round toothed saddle
    parts.append(s3d.at(s3d.material(s3d.box("lift_arm", 110, 380, 48), *JACK_RED), y=-40, z=125, rx=-14))
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("saddle", 118, 28), *STEEL), y=-190, z=185))
        # Long angled steel pump handle + rubber grip
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_handle", 30, 960), *JACK_RED), y=290, z=95, rx=-28))
        parts.append(s3d.at(s3d.material(s3d.cylinder("grip", 38, 165), *RUBBER), y=735, z=940, rx=-28))
    asm = s3d.assembly("garage_jack_hydraulic_floor", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
