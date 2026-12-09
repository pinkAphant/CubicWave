"""Mobile trailer-mounted dunk tank with fold-down target arm and rear steps."""
import sand3d as s3d

STEEL = ("steel", "#34383E")
RUBBER = ("rubber", "#1C1E22")
WATER = ("water", "#2A88C8")
YELLOW = ("painted_metal", "#E8B820")
RED = ("painted_metal", "#D43828")

WIDTH = 2400
DEPTH = 1850
HEIGHT = 2550


def build():
    parts = []
    # Trailer chassis & bed (z=180..420)
    chassis = s3d.at(s3d.material(s3d.box("trailer_chassis", WIDTH, DEPTH, 240), *STEEL), z=180)
    bed = s3d.at(s3d.material(s3d.box("trailer_bed", WIDTH - 120, DEPTH - 120, 40), *STEEL), z=420)
    tongue = s3d.at(s3d.material(s3d.box("trailer_tongue", 120, 620, 80), *STEEL), y=-1180, z=220)
    parts.extend([chassis, bed, tongue])

    # Trailer tires seated at z=0
    with s3d.facets(12):
        for sx in (-1, 1):
            tire = s3d.at(s3d.material(s3d.cylinder(f"trailer_tire_{sx}", 420, 180), *RUBBER), x=sx * 1110, y=120, z=210, ry=90)
            parts.append(tire)

    # Open-top water tank seated on trailer bed (z=460..1460)
    tank_outer = s3d.at(s3d.material(s3d.box("dunk_tank_outer", 1400, 1400, 1000), *STEEL), x=-280, z=460)
    tank_cav = s3d.at(s3d.box("dunk_tank_cavity", 1280, 1280, 920), x=-280, z=540)
    tank = s3d.cut(tank_outer, tank_cav)
    water = s3d.at(s3d.material(s3d.box("tank_water", 1260, 1260, 760), *WATER), x=-280, z=540)
    parts.extend([tank, water])

    # Fold-down target arm & seat platform (z=1460..2550)
    platform = s3d.at(s3d.material(s3d.box("target_platform", 680, 680, 80), *YELLOW), x=760, y=0, z=1460)
    post = s3d.at(s3d.material(s3d.box("target_post", 120, 120, 1010), *STEEL), x=760, y=0, z=1540)
    arm = s3d.at(s3d.material(s3d.box("target_arm", 1120, 80, 80), *YELLOW), x=240, y=0, z=2470)
    target = s3d.at(s3d.material(s3d.box("target_sign", 320, 40, 320), *RED), x=-280, y=0, z=2150)
    parts.extend([platform, post, arm, target])

    # Rear steps (z=0..460)
    step1 = s3d.at(s3d.material(s3d.box("rear_step_1", 680, 220, 220), *STEEL), x=760, y=780, z=0)
    step2 = s3d.at(s3d.material(s3d.box("rear_step_2", 680, 220, 420), *STEEL), x=760, y=560, z=0)
    parts.extend([step1, step2])

    return s3d.assembly("ev_dunk_tank_trailer_mounted_tank", *parts)
