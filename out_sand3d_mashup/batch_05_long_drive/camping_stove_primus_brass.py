"""Vintage domed-brass Primus kerosene pressure camp stove with 3 curved pot legs (210x210x245 mm)."""
import sand3d as s3d

BRASS = ("brass", "#C9A044")
COPPER = ("copper", "#B86E42")
STEEL = ("steel", "#4C5054")


def build():
    parts = []
    with s3d.facets(20):
        parts.append(s3d.material(s3d.cylinder("tank_base", 180, 72), *BRASS))
        parts.append(s3d.at(s3d.material(s3d.cone("tank_dome", 180, 32, d2=80), *BRASS), z=72))
        parts.append(s3d.at(s3d.material(s3d.cylinder("riser", 22, 75), *BRASS), z=100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("burner_bell", 68, 42), *COPPER), z=172))
        parts.append(s3d.at(s3d.material(s3d.torus("pot_ring", 185, 14), *STEEL), z=225))
        # Pump plunger tube sticking out side
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_tube", 24, 65), *BRASS), x=72, z=52, ry=72))
    import math
    for i in range(3):
        ang = i * 120
        rad = math.radians(ang)
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_{i}", 14, 14, 210), *STEEL), x=math.cos(rad) * 86, y=math.sin(rad) * 86, z=24, rz=ang))
    asm = s3d.assembly("camping_stove_primus_brass", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
