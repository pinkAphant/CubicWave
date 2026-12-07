"""Heavy red steel skid-mounted diesel transfer tank with top electric pump and hose nozzle (1320x780x1180 mm)."""
import sand3d as s3d

TANK_RED = ("painted_metal", "#9E2E26")
SKID = ("steel", "#3A3E42")
HOSE = ("rubber", "#202224")
ALU = ("aluminium", "#A6ACB2")


def build():
    parts = []
    for sy in (-320, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"skid_{sy}", 1320, 110, 95), *SKID), y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tank_cube", 1240, 740, 740), *TANK_RED), z=95))
    # Top electric transfer pump + meter + nozzle holster
    parts.append(s3d.at(s3d.material(s3d.box("pump_motor", 240, 180, 210), *SKID), x=-360, z=835))
    parts.append(s3d.at(s3d.material(s3d.box("flow_meter", 150, 140, 145), *ALU), x=-140, z=835))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fill_cap", 95, 65), *ALU), x=380, z=835))
        parts.append(s3d.at(s3d.material(s3d.torus("hose_coil", 310, 26), *HOSE), x=-220, y=-390, z=480, rx=90))
    asm = s3d.assembly("fuel_tank_jobsite_skid", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
