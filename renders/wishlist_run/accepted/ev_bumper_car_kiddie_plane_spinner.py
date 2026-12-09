"""Stylized low-poly kiddie plane spinner bumper car seated at z=0."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E68B8")
BIRCH = ("birch", "#D8B078")
RUBBER = ("rubber", "#22252A")
STEEL = ("brushed_steel", "#B8C0C8")
BLACK = ("painted_metal", "#1E2024")


def build():
    parts = []
    with s3d.facets(12):
        # Four chunky rubber bumper tires at z=0
        for i, (tx, ty) in enumerate(((-340, -260), (340, -260), (-340, 260), (340, 260))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tire_{i}", 220, 120), *RUBBER), x=tx, y=ty, z=0))

    # Stubby biplane ride pod chassis (1120 x 760 x 220 at z=110)
    chassis = s3d.at(s3d.material(s3d.box("plane_chassis", 1120, 760, 220), *BLUE), z=110)
    parts.append(chassis)

    # Front rubber bumper ring & rear bumper bar
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.torus("front_bumper", 760, 64), *RUBBER), x=0, y=-420, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("rear_bumper", 1040, 64, 64), *RUBBER), x=0, y=410, z=180))

    # Birch front propeller spinner cone + 4 blades (reaching y=-760 -> total Y=1520 mm)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("prop_spinner", 140, 180, d2=24), *BIRCH), x=0, y=-380, z=220, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("prop_blade_v", 48, 20, 560), *BIRCH), x=0, y=-550, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("prop_blade_h", 560, 20, 48), *BIRCH), x=0, y=-550, z=220))

    # Stubby biplane wings (spanning X=-790..+790 -> total X=1580 mm)
    parts.append(s3d.at(s3d.material(s3d.box("lower_wing", 1580, 280, 36), *BLUE), x=0, y=-40, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("upper_wing", 1480, 260, 36), *BLUE), x=0, y=-40, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("wing_strut_l", 36, 36, 200), *STEEL), x=-480, y=-40, z=276))
    parts.append(s3d.at(s3d.material(s3d.box("wing_strut_r", 36, 36, 200), *STEEL), x=480, y=-40, z=276))

    # Rear vertical tail fin (z=330..1150)
    parts.append(s3d.at(s3d.material(s3d.box("tail_fin", 44, 320, 820), *BLUE), x=0, y=300, z=330))

    # Driver seat + joystick
    parts.append(s3d.at(s3d.material(s3d.box("driver_seat", 420, 360, 260), *BLACK), x=0, y=120, z=330))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("joystick_stem", 24, 140), *STEEL), x=0, y=-120, z=330))
        parts.append(s3d.at(s3d.material(s3d.sphere("joystick_knob", 48), *BLACK), x=0, y=-120, z=460))

    return s3d.assembly("ev_bumper_car_kiddie_plane_spinner", *parts)
