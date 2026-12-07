"""Improvised wasteland auxiliary fuel tank welded from two linked oil drums on skids (1360x920x740 mm)."""
import sand3d as s3d

DRUM_A = ("steel", "#6E4228")
DRUM_B = ("painted_metal", "#4C5A3E")
PIPE = ("steel", "#45484C")


def build():
    parts = []
    for sy in (-320, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"skid_{sy}", 1340, 75, 75), *PIPE), y=sy, z=0))
    with s3d.facets(20):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_l", 572, 875), *DRUM_A), x=-340, y=438, z=360, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_r", 572, 875), *DRUM_B), x=340, y=438, z=360, rx=90))
        # Crossover balance pipe & vent stack
        parts.append(s3d.at(s3d.material(s3d.cylinder("crossover", 52, 680), *PIPE), x=-340, y=-320, z=655, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vent_stack", 38, 120), *PIPE), x=0, y=-320, z=655))
    asm = s3d.assembly("fuel_tank_wasteland_dual_drum", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
