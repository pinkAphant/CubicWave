"""Short weathered pine timber-derrick homestead desert windmill with 8-blade rotor (1400x1500x3250 mm)."""
import sand3d as s3d

PINE = ("pine", "#8A6B48")
GALV = ("brushed_steel", "#959CA2")
RUST = ("steel", "#6D4128")


def build():
    parts = []
    for sx, ry in ((-460, 7), (460, -7)):
        for sy, rx in ((-460, -7), (460, 7)):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 95, 95, 2650), *PINE), x=sx, y=sy, z=0, rx=rx, ry=ry))
    for hz, span in ((800, 820), (1700, 600), (2550, 420)):
        parts.append(s3d.at(s3d.material(s3d.box(f"plat_{hz}", span, span, 48), *PINE), z=hz))
    parts.append(s3d.at(s3d.material(s3d.box("head", 160, 280, 175), *RUST), z=2620))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_pipe", 42, 2620), *RUST), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hub", 140, 120), *RUST), y=-185, z=2705, rx=90))
    for i in range(8):
        parts.append(s3d.at(s3d.material(s3d.box(f"sail_{i}", 145, 16, 480), *GALV), y=-230, z=2705, ry=i * 45))
    parts.append(s3d.at(s3d.material(s3d.box("boom", 34, 860, 34), *PINE), y=520, z=2700))
    parts.append(s3d.at(s3d.material(s3d.box("vane", 20, 480, 380), *GALV), y=910, z=2520))
    asm = s3d.assembly("desert_windmill_wooden_derrick", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
