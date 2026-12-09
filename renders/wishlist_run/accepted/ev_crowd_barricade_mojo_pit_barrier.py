"""Heavy aluminium folding front-of-stage Mojo barrier with anti-climb wall, roll bar, and rear step."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD4")
STEEL = ("steel", "#343A40")
RUBBER = ("rubber", "#1E2024")

WIDTH = 1200
DEPTH = 1250
HEIGHT = 1220


def build():
    parts = []
    # Heavy aluminium folding front-of-stage Mojo barrier (1200 x 1250 x 1220 mm)
    for sx in (-560, 560):
        parts.append(s3d.at(s3d.material(s3d.box(f"end_post_{sx}", 40, 40, HEIGHT), *ALU), x=sx, y=0, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}", 80, 1250, 40), *STEEL), x=sx, y=0, z=0))

    # Perforated anti-climb wall (front)
    parts.append(s3d.at(s3d.material(s3d.box("anti_climb_wall", 1120, 24, 960), *ALU), x=0, y=-120, z=40))
    # Top roll bar (z = 1180..1220)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_roll_bar", 40, 1160), *ALU), x=-580, y=-120, z=1200, ry=90))
        # Rear security step (z = 400..440)
        parts.append(s3d.at(s3d.material(s3d.box("rear_security_step", 1120, 220, 40), *RUBBER), x=0, y=120, z=400))
        parts.append(s3d.at(s3d.material(s3d.box("step_leg_l", 40, 40, 400), *STEEL), x=-520, y=120, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("step_leg_r", 40, 40, 400), *STEEL), x=520, y=120, z=0))

    return s3d.assembly("ev_crowd_barricade_mojo_pit_barrier", *parts)
